import gradio as gr
import re

def detected_labels(text: str, regexp: str, mark_as: str) -> list[dict]:
    entities = []

    for match in re.finditer(regexp, text):
        entities.append(
            {
                "entity": mark_as,
                "start": match.start(),
                "end": match.end(),
            }
        )
    return entities

def detect_entities(text: str) -> dict:
    entities = (
        detected_labels(text, r"\s{2,}", "зайві пробіли")
        +detected_labels(text, r"[.,!?][А-Яа-яІіЇїЄєҐґA-Za-z]", "відсутній пробіл")
        +detected_labels(text, r"\b[А-Яа-яІіЇїЄєҐґa-zA-Z]+\d+[А-Яа-яІіЇїЄєҐґa-zA-Z]*\b", "цифра в слові")
    )

    entities.sort(key=lambda x: x["start"])

    return {
        "text": text,
        "entities": entities,
    }

app = gr.Interface(
    fn=detect_entities,
    inputs=gr.Text(label="Введіть текст", placeholder="Введіть текст для перевірки"),
    outputs=gr.HighlightedText(
        label="Розмічений текст",
        color_map={
            "зайві пробіли": "red",
            "відсутній пробіл": "blue",
            "цифра в слові": "yellow"
        }
    ),
    flagging_mode="never",
)

if __name__ == "__main__":
    app.launch()