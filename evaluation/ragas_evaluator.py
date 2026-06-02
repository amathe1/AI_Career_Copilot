from datasets import Dataset

from ragas import evaluate

from ragas.metrics import (
    faithfulness,
    answer_relevancy,
    context_precision,
    context_recall
)


def evaluate_rag(
    question,
    answer,
    contexts,
    ground_truth
):

    dataset = Dataset.from_dict({

        "user_input": [
            question
        ],

        "response": [
            answer
        ],

        "retrieved_contexts": [
            contexts
        ],

        "reference": [
            ground_truth
        ]
    })

    result = evaluate(

        dataset=dataset,

        metrics=[

            faithfulness,

            answer_relevancy,

            context_precision,

            context_recall
        ]
    )

    return result