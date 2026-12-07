import gradio as gr

# CodeAlpha Internship - Task 1: Flashcard Quiz App

DEFAULT_CARDS = [
    {"question": "What is Python?", "answer": "Python is a high-level programming language."},
    {"question": "What is HTML?", "answer": "HTML is used to structure web pages."},
    {"question": "What is CSS?", "answer": "CSS is used to style web pages."},
    {"question": "What does AI stand for?", "answer": "AI stands for Artificial Intelligence."},
    {"question": "What is a variable?", "answer": "A variable stores a value in a program."},
    {"question": "What is a loop?", "answer": "A loop repeats a block of code."},
    {"question": "What is an algorithm?", "answer": "An algorithm is a step-by-step method for solving a problem."},
    {"question": "What is a function?", "answer": "A function is a reusable block of code."},
    {"question": "What is a database?", "answer": "A database is an organized collection of data."},
    {"question": "What is OOP?", "answer": "OOP stands for Object-Oriented Programming."},
]


def card_text(cards, index, reveal=False):
    if not cards:
        return "### No flashcards available\nAdd a flashcard below to begin.", "", "0 / 0"
    index = max(0, min(index, len(cards) - 1))
    question = f"### Card {index + 1}\n\n{cards[index]['question']}"
    answer = f"**Answer:** {cards[index]['answer']}" if reveal else ""
    counter = f"{index + 1} / {len(cards)}"
    return question, answer, counter


def reveal_answer(cards, index):
    return card_text(cards, index, True)


def move_card(cards, index, step):
    if cards:
        index = (index + step) % len(cards)
    return (index, *card_text(cards, index, False))


def add_card(cards, question, answer):
    cards = list(cards)
    if not question.strip() or not answer.strip():
        return cards, max(0, len(cards) - 1), *card_text(cards, max(0, len(cards) - 1)), "Enter both a question and an answer."
    cards.append({"question": question.strip(), "answer": answer.strip()})
    index = len(cards) - 1
    return cards, index, *card_text(cards, index), "Flashcard added successfully."


def load_current(cards, index):
    if not cards:
        return "", ""
    return cards[index]["question"], cards[index]["answer"]


def update_card(cards, index, question, answer):
    cards = list(cards)
    if not cards:
        return cards, index, *card_text(cards, index), "There is no card to edit."
    if not question.strip() or not answer.strip():
        return cards, index, *card_text(cards, index), "Enter both a question and an answer."
    cards[index] = {"question": question.strip(), "answer": answer.strip()}
    return cards, index, *card_text(cards, index), "Flashcard updated."


def delete_card(cards, index):
    cards = list(cards)
    if not cards:
        return cards, 0, *card_text(cards, 0), "There is no card to delete."
    cards.pop(index)
    index = min(index, len(cards) - 1) if cards else 0
    return cards, index, *card_text(cards, index), "Flashcard deleted."


with gr.Blocks(title="CodeAlpha Flashcard Quiz App", theme=gr.themes.Soft()) as demo:
    gr.Markdown(
        "# 📚 CodeAlpha Flashcard Quiz App\n"
        "Study with question-and-answer cards. Reveal answers, move between cards, "
        "and add, edit, or delete your own flashcards."
    )

    cards_state = gr.State([card.copy() for card in DEFAULT_CARDS])
    index_state = gr.State(0)

    question_display = gr.Markdown()
    answer_display = gr.Markdown()
    counter_display = gr.Markdown("1 / 10")

    with gr.Row():
        reveal_btn = gr.Button("Show Answer", variant="primary")
        previous_btn = gr.Button("Previous")
        next_btn = gr.Button("Next")

    gr.Markdown("---\n## Manage Flashcards")
    with gr.Accordion("Add a flashcard", open=True):
        new_question = gr.Textbox(label="Question", placeholder="Type your question")
        new_answer = gr.Textbox(label="Answer", placeholder="Type the answer", lines=2)
        add_btn = gr.Button("Add Flashcard", variant="primary")

    with gr.Accordion("Edit or delete the current flashcard", open=False):
        edit_question = gr.Textbox(label="Question")
        edit_answer = gr.Textbox(label="Answer", lines=2)
        load_btn = gr.Button("Load Current Card")
        save_btn = gr.Button("Save Changes")
        delete_btn = gr.Button("Delete Current Card", variant="stop")

    status = gr.Markdown("Ready.")

    demo.load(
        lambda cards, idx: card_text(cards, idx),
        inputs=[cards_state, index_state],
        outputs=[question_display, answer_display, counter_display],
    )
    reveal_btn.click(
        reveal_answer, [cards_state, index_state],
        [question_display, answer_display, counter_display]
    )
    previous_btn.click(
        lambda cards, idx: move_card(cards, idx, -1),
        [cards_state, index_state],
        [index_state, question_display, answer_display, counter_display],
    )
    next_btn.click(
        lambda cards, idx: move_card(cards, idx, 1),
        [cards_state, index_state],
        [index_state, question_display, answer_display, counter_display],
    )
    add_btn.click(
        add_card,
        [cards_state, new_question, new_answer],
        [cards_state, index_state, question_display, answer_display, counter_display, status],
    ).then(lambda: ("", ""), outputs=[new_question, new_answer])
    load_btn.click(
        load_current, [cards_state, index_state], [edit_question, edit_answer]
    )
    save_btn.click(
        update_card,
        [cards_state, index_state, edit_question, edit_answer],
        [cards_state, index_state, question_display, answer_display, counter_display, status],
    )
    delete_btn.click(
        delete_card,
        [cards_state, index_state],
        [cards_state, index_state, question_display, answer_display, counter_display, status],
    )


if __name__ == "__main__":
    demo.launch()
