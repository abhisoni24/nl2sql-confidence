"""Prompt construction. All wording comes from ``cfg.prompt``."""

from __future__ import annotations

from omegaconf import DictConfig


def render_demos(prompt_cfg: DictConfig, demos: list[dict] | None) -> str:
    """Few-shot block for templates with a ``{demos}`` slot ("" when there are none)."""
    if not demos or "demo_template" not in prompt_cfg:
        return ""
    # One blank line after each demo (YAML block scalars may strip trailing newlines).
    return "".join(prompt_cfg.demo_template.format(question=d["question"], sql=d["sql"])
                   .rstrip("\n") + "\n\n" for d in demos)


def user_message(prompt_cfg: DictConfig, schema: str, question: str,
                 demos: list[dict] | None = None) -> str:
    fields = {"schema": schema, "question": question.strip()}
    if "{demos}" in prompt_cfg.user_template:
        fields["demos"] = render_demos(prompt_cfg, demos)
    return prompt_cfg.user_template.format(**fields)


def build_prompt(prompt_cfg: DictConfig, tokenizer, schema: str, question: str,
                 demos: list[dict] | None = None) -> str:
    """Chat-formatted prompt ending with the pre-filled assistant prefix.

    Example tail of the returned string (Qwen chat format)::

        <|im_start|>assistant
        ```sql
    """
    messages = [
        {"role": "system", "content": prompt_cfg.system},
        {"role": "user", "content": user_message(prompt_cfg, schema, question, demos)},
    ]
    text = tokenizer.apply_chat_template(
        messages, tokenize=False, add_generation_prompt=True
    )
    return text + prompt_cfg.assistant_prefix
