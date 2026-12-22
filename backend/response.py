from typing import Any


def extract_answer_text(content: Any) -> str:
    if isinstance(content, str):
        answer = content
    elif isinstance(content, list):
        text_blocks = [
            block
            for block in content
            if isinstance(block, dict)
            and block.get("type") == "text"
            and isinstance(block.get("text"), str)
        ]
        final_answer_blocks = [
            block for block in text_blocks if block.get("phase") == "final_answer"
        ]
        if final_answer_blocks:
            answer = "\n".join(block["text"] for block in final_answer_blocks)
        else:
            answer = "\n".join(
                block["text"] if isinstance(block, dict) else block
                for block in content
                if isinstance(block, str)
                or (
                    isinstance(block, dict)
                    and block.get("type") == "text"
                    and block.get("phase") is None
                    and isinstance(block.get("text"), str)
                )
            )
    else:
        raise TypeError(
            "Agent response content must be a string or a list of content blocks"
        )

    answer = answer.strip()
    if not answer:
        raise ValueError("Agent response contained no final answer text")
    return answer
