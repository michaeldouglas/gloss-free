# signing-activity-experimental-20261208T131500Z-full-v2-r2

Status: `EXPERIMENTAL_NOT_SCIENTIFICALLY_VALIDATED`.

## Intended scope

Experimental screening for visible signing-activity candidates from pose/hand motion features. It does not identify Libras, validate linguistic content, or decide gloss-free translation readiness.

## Training and evaluation evidence

Counts and metrics below are conditional on the declared source labels. MINDS/V-LIBRASIL source task labels are preliminary positives; selected HMDB action labels are weak negative candidates, not verified negatives. No specialist-reviewed reference examples were available.

```json
{
  "training_counts_by_partition_and_reliability": {
    "SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "test": 1449,
      "train": 1947,
      "validation": 1453
    },
    "WEAK_NEGATIVE_CANDIDATE": {
      "test": 413,
      "train": 2296,
      "validation": 458
    }
  },
  "held_out_test_metrics_against_declared_labels": {
    "balanced_accuracy": 0.9929115345474961,
    "confusion_matrix_labels": [
      "HMDB_WEAK_NEGATIVE_CANDIDATE",
      "SIGN_ACTIVITY_PRELIMINARY"
    ],
    "confusion_matrix": [
      [
        408,
        5
      ],
      [
        3,
        1446
      ]
    ],
    "per_label": {
      "HMDB_WEAK_NEGATIVE_CANDIDATE": {
        "precision": 0.9927007299270073,
        "recall": 0.9878934624697336,
        "f1": 0.9902912621359223,
        "support": 413
      },
      "SIGN_ACTIVITY_PRELIMINARY": {
        "precision": 0.9965541006202618,
        "recall": 0.9979296066252588,
        "f1": 0.9972413793103448,
        "support": 1449
      }
    }
  },
  "held_out_test_metrics_by_source_and_reliability": {
    "HMDB51|WEAK_NEGATIVE_CANDIDATE": {
      "n": 413,
      "correct_against_declared_label": 408,
      "incorrect_against_declared_label": 5,
      "weak_label_false_positive_candidates": 5,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Counts are conditional on source labels and reliability class; not gold-reference error rates."
    },
    "minds-libras-raw|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 100,
      "correct_against_declared_label": 100,
      "incorrect_against_declared_label": 0,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Counts are conditional on source labels and reliability class; not gold-reference error rates."
    },
    "v-librasil-raw|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1349,
      "correct_against_declared_label": 1346,
      "incorrect_against_declared_label": 3,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 3,
      "interpretation": "Counts are conditional on source labels and reliability class; not gold-reference error rates."
    }
  },
  "held_out_test_metrics_by_source_label_and_reliability": {
    "HMDB51|brush_hair|WEAK_NEGATIVE_CANDIDATE": {
      "n": 12,
      "correct_against_declared_label": 11,
      "incorrect_against_declared_label": 1,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 1,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "HMDB51|cartwheel|WEAK_NEGATIVE_CANDIDATE": {
      "n": 13,
      "correct_against_declared_label": 13,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 0,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "HMDB51|catch|WEAK_NEGATIVE_CANDIDATE": {
      "n": 14,
      "correct_against_declared_label": 14,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 0,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "HMDB51|climb|WEAK_NEGATIVE_CANDIDATE": {
      "n": 11,
      "correct_against_declared_label": 11,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 0,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "HMDB51|climb_stairs|WEAK_NEGATIVE_CANDIDATE": {
      "n": 23,
      "correct_against_declared_label": 23,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 0,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "HMDB51|dive|WEAK_NEGATIVE_CANDIDATE": {
      "n": 17,
      "correct_against_declared_label": 17,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 0,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "HMDB51|drink|WEAK_NEGATIVE_CANDIDATE": {
      "n": 17,
      "correct_against_declared_label": 17,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 0,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "HMDB51|eat|WEAK_NEGATIVE_CANDIDATE": {
      "n": 11,
      "correct_against_declared_label": 11,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 0,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "HMDB51|fall_floor|WEAK_NEGATIVE_CANDIDATE": {
      "n": 8,
      "correct_against_declared_label": 8,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 0,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "HMDB51|golf|WEAK_NEGATIVE_CANDIDATE": {
      "n": 10,
      "correct_against_declared_label": 10,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 0,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "HMDB51|hit|WEAK_NEGATIVE_CANDIDATE": {
      "n": 16,
      "correct_against_declared_label": 16,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 0,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "HMDB51|jump|WEAK_NEGATIVE_CANDIDATE": {
      "n": 9,
      "correct_against_declared_label": 9,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 0,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "HMDB51|kick_ball|WEAK_NEGATIVE_CANDIDATE": {
      "n": 13,
      "correct_against_declared_label": 13,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 0,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "HMDB51|pour|WEAK_NEGATIVE_CANDIDATE": {
      "n": 14,
      "correct_against_declared_label": 11,
      "incorrect_against_declared_label": 3,
      "predicted_sign_activity_count": 3,
      "weak_label_false_positive_candidates": 3,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "HMDB51|push|WEAK_NEGATIVE_CANDIDATE": {
      "n": 15,
      "correct_against_declared_label": 14,
      "incorrect_against_declared_label": 1,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 1,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "HMDB51|ride_bike|WEAK_NEGATIVE_CANDIDATE": {
      "n": 13,
      "correct_against_declared_label": 13,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 0,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "HMDB51|ride_horse|WEAK_NEGATIVE_CANDIDATE": {
      "n": 19,
      "correct_against_declared_label": 19,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 0,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "HMDB51|run|WEAK_NEGATIVE_CANDIDATE": {
      "n": 27,
      "correct_against_declared_label": 27,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 0,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "HMDB51|shoot_ball|WEAK_NEGATIVE_CANDIDATE": {
      "n": 17,
      "correct_against_declared_label": 17,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 0,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "HMDB51|shoot_bow|WEAK_NEGATIVE_CANDIDATE": {
      "n": 12,
      "correct_against_declared_label": 12,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 0,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "HMDB51|situp|WEAK_NEGATIVE_CANDIDATE": {
      "n": 18,
      "correct_against_declared_label": 18,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 0,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "HMDB51|somersault|WEAK_NEGATIVE_CANDIDATE": {
      "n": 16,
      "correct_against_declared_label": 16,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 0,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "HMDB51|swing_baseball|WEAK_NEGATIVE_CANDIDATE": {
      "n": 17,
      "correct_against_declared_label": 17,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 0,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "HMDB51|throw|WEAK_NEGATIVE_CANDIDATE": {
      "n": 8,
      "correct_against_declared_label": 8,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 0,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "HMDB51|walk|WEAK_NEGATIVE_CANDIDATE": {
      "n": 63,
      "correct_against_declared_label": 63,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 0,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "minds-libras-raw|Acontecer|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 5,
      "correct_against_declared_label": 5,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 5,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "minds-libras-raw|Aluno|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 5,
      "correct_against_declared_label": 5,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 5,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "minds-libras-raw|Amarelo|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 5,
      "correct_against_declared_label": 5,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 5,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "minds-libras-raw|America|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 5,
      "correct_against_declared_label": 5,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 5,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "minds-libras-raw|Aproveitar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 5,
      "correct_against_declared_label": 5,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 5,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "minds-libras-raw|Bala|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 5,
      "correct_against_declared_label": 5,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 5,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "minds-libras-raw|Banco|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 5,
      "correct_against_declared_label": 5,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 5,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "minds-libras-raw|Banheiro|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 5,
      "correct_against_declared_label": 5,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 5,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "minds-libras-raw|Barulho|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 5,
      "correct_against_declared_label": 5,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 5,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "minds-libras-raw|Cinco|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 5,
      "correct_against_declared_label": 5,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 5,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "minds-libras-raw|Conhecer|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 5,
      "correct_against_declared_label": 5,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 5,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "minds-libras-raw|Espelho|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 5,
      "correct_against_declared_label": 5,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 5,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "minds-libras-raw|Esquina|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 5,
      "correct_against_declared_label": 5,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 5,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "minds-libras-raw|Filho|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 5,
      "correct_against_declared_label": 5,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 5,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "minds-libras-raw|Maca|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 5,
      "correct_against_declared_label": 5,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 5,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "minds-libras-raw|Medo|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 5,
      "correct_against_declared_label": 5,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 5,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "minds-libras-raw|Ruim|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 5,
      "correct_against_declared_label": 5,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 5,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "minds-libras-raw|Sapo|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 5,
      "correct_against_declared_label": 5,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 5,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "minds-libras-raw|Vacina|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 5,
      "correct_against_declared_label": 5,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 5,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "minds-libras-raw|Vontade|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 5,
      "correct_against_declared_label": 5,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 5,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Abacaxi|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Abanar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Abandonar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Abelha|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Abençoar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Aborto|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Abraço|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Abrir a janela|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Abrir a porta|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Abóbora|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Acabar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Academia|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Aceitar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Acenar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Acidente|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Acima|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Acompanhar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Aconselhar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Acontecer|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Acordar (alarme)|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Acrescentar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Adaptar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Adiante|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Adiar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Admitir|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Adquirir|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Adulto|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Advertir|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Afogar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Agarrar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Agasalho|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Agir (fazer)|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Agitar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Agora|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Agradável|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Agressivo|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Ainda|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Ajoelhar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Ajudar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Alarme|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Alce|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Alfinete|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Algo|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Alguns|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Alimentação|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Almofada|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Almoço|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Alto|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Altura|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Aluno do Segundo Ano do Ensino Médio|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Amanhã|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Amarelo|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Amargo|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Ambiente|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Ambos|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Amigo|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Amigável|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Analisar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Andorinha|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Angustiado|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Animado|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Animal|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Animal mimado|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Aniversário|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Anjo|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Ano|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Antecipar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Anteriormente|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Antes|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Anunciar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Ao redor|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Apagar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Apagar o quadro|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Apaixonar-se|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Aparelho auditivo|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Apito|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Aplauso|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Apoio|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Apontar para|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Aposto|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Aprender|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Aprovar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Aqui|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Ar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Aranha|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Argumentar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Arma de fogo|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Armazenado|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Armário|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Arquivo|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Arrepios|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Arte|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Artigo|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Asno|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Aspirar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Assalto|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Assim|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Assinatura|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Assistir|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Associação|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Assumir|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Atitude|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Atividade|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Ato de remar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Atrás|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Até agora|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Atônito|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Audiência|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Aumentar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Ausente|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Autoridade|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Avaliar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Aviso|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Avião|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Avó|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Avô|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Azul|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Ação|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Açúcar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Bagunçado|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Balanço|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Baleia|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Balão|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Banana|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Banheiro|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Banho|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Barato|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Barba|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Barbear|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Barco|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Barco a vela|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Barra (haste)|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Barulho|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Basquetebol|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Batata|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Bater papo|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Bateria|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Batida (pancada)|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Batida (ritmo)|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Bebida|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Bebê|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Beijo|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Beisebol|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Bem|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Benefício|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Bermuda|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Biblioteca|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Bicicleta|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Bigode|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Bilhão|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Biologia|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Biquini|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Bisbilhotar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Biscoito|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Bloquear|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Bobo|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Bocejar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Bode|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Boi|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Bola|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Bolo|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Bolsa|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Bomba|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Bombeiro|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Bonito|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Borboleta|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Borracha|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Borrifador|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Bota|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 0,
      "incorrect_against_declared_label": 1,
      "predicted_sign_activity_count": 0,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 1,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Botão (broche)|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Boxe (esporte)|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Branco|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Breve|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Brigar (dar porrada)|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Brilhar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Brilho|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Brinco|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Broca|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Bronzeamento|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Buzina|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Básico|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Bêbado|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Búfalo|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Cabelo|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Cabeça|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Cabeça fria|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Cabeçudo|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Cada|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Cadeira de Balanço|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Cadeira de rodas|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Cafeteria|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Café|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Cair|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Caixa|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Caixa de som|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Calculadora|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Cale-se|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Calmo|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Caloroso|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Calouro|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Calça|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Cama|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Caminhada|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Campainha|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Campeão|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Cancelar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Canguru|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Cansado|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Capacete|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Capital|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Capítulo|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Careca|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Carne|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Caro|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Carpinteiro|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Carrinho de mão|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Carro|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Carteira de bolso|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Cartão de Crédito|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Casa|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Casaco|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Casamento|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Católico|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Causa|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Cavalo|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Caxumba|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Caçando|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Cebola|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Cego|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Centro|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Cerca (barreira)|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Cereal|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Certificar (atestar)|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Cerveja|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Cesta (de feira)|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Chamada por telefone|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Chance|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Chapéu|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Chave|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Chave de fenda|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Chefe|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Chegar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Chegar a algum lugar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Cheio|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Cheiro|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Chicote|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Chinelo de dedo|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Chique|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Chocolate|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Choro|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Chute|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Chuva|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Chuveiro|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Chá|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Chão|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Ciclo|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Cidade|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Cigarro|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Cintura|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Cinza (cor)|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Cirurgia|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Citação|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Ciumento|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Ciência|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Claro|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Classe|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Clima|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Cobertor|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Coco|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Coelho|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Cola|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Colaborar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Colapso|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Colar grau|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Coletar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Colocar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Colégio|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Com frequência|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Com licença|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Com medo|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Com sede|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Comemorar (celebrar)|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Comer|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Comer com faca|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Comer à noite|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Começar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Comissão|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Como|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Compaixão|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Comparar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Comportamento (conduta)|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Comprar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Compreender|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Compromisso marcado|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Computador|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Computador portátil|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Comunicar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Conceito|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Conclusão|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Concordar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Condutor|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Conduzir|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Confortável|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Confrontar (enfrentar)|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Confuso|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Congelar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Conseguindo|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Consertar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Constituição|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Construir|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Contagem|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Contato|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Continuar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Contra|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Controle|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Conversar consigo mesmo|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Convocar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Cor|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Corado|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Coração|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Corda|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Corda usada pra pular|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Cordão (colar)|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Coroa|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Corpo|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Correr atrás|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Correspondente|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Correto|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Cortar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Corte com tesoura|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Corte de Cabelo|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Costurar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Cotovelo|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Creme dental|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Crescer|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Criança|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Criar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Cristo|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Cronograma|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Cruel|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Cruz|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Cueca|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Cuidado|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Culpar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Cultura|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Cumprimento|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Curioso|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Currículo|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Curva|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Cuspir|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Cálculo|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Cálice|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Câmera|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Céu|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Cílios|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Círculo|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Cócegas|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Cópia|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Dança|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Dar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|De cabeça baixa|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|De novo|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|De vez em quando|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Decidir|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Decolar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Decorar (ornamentar)|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Dedo|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Defender (proteger)|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Deitar-se|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Deixar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Delicioso|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Demitido|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Demitir|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Democracia|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Departamento|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Depender|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Depois (mais tarde)|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Deprimir|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Depósito|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Derramar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Desafio|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Desaparecido|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Desapontamento|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Desassistido|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Desatento|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Descobrir|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Desconectar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Descuidado (irresponsável)|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Desculpa|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Desejo|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Desenvolver|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Desgosto|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Desistir|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Desperdício|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Destruir|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Deteriorar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Deus|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Devemos|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Dever de casa|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Devolver|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Dia|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Dicionário|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Difícil|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Diminuir|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Dinheiro|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Dinossauro|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Diploma|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Direcionar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Direito|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Direto|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Dirigir|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Disciplina|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Discordar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Discriminar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Discutir (debater)|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Disparar flecha|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Disponível|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Disputar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Distribuir|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Diversão|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Dividir|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Divórcio|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Dizer|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Diálogo|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Doce|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Documento|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Doente|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Doloroso|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Dor de cabeça|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Dor de garganta|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Dor de ouvido|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Dormir|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Dormitório|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Drogado|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Duas semanas|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Duplicar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Dólar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Dúvida (incerteza)|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Economizar dinheiro|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Econômico|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Educado|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Ego|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Elefante|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Elementar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Elevador|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Elástico|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Elétrico|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Em branco|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Em cima|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Em dobro|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Em marcha (andar)|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Em vez de|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Embaixo|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Embaraçar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Emergência|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Emoção|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Empenho|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Emprego (trabalho)|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Empresa|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Emprestar algo|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Encaracolado|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Encerrar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Encontrar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Encorajar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Endereço|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 0,
      "incorrect_against_declared_label": 1,
      "predicted_sign_activity_count": 0,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 1,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Energia|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Enfatizar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Enfermeira|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Enganar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Engraçado|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Enquanto isso|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Ensaiar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Ensinar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Enterrar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Entrar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Entrar em algo|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Entre|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Entrevista|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Envergonhado|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Enviando mensagem de texto|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Enviar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Enviar e-mail|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Enviar mensagem de texto|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Equipamento|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Equipe|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Ereto|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Erro|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Escada|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Escapar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Escola|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Escolher|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Escorregadio|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Escova de cabelo|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Escova de dente|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Escovar os dentes|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Escravo|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Escrever|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Escurecer|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Escuro (sombrio)|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Esforço|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Esfregar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Espaguete|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Especialista|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Espelho|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Espera|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Esperança (torcer pra dar certo)|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Esperar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Espere|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Esperto (inteligente)|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Espinha|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Espirrar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Esquecer|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Esquerda|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Estado|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Estatística|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Estimular|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Estrangeiro|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Estranho|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Estrela|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Estrutura|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Estudo|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Estúpido|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Etc|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Eu amo você|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Eu vejo|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Evitar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Exato|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Exceder (passar, ir além)|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Excluir|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Executar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Exercite-se|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Expandir|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Experimentar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Explicar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Explodir|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Expor|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Expressar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Expressão facial|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Faca|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Facada|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Face (rosto)|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Faculdade|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Falhar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Falsidade|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Falso|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Faminto|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Família|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Fantasma|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Farol|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Fascinar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Favorito|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Faz|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Fazenda|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Fechado|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Fechar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Fechar a porta|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Federal|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Feijões|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Feio|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Feliz|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Ferver|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Festa|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Ficar com vergonha|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Ficha de registro|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Filha|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Filho|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Filmadora|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Filme|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Fim|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Fim de semana|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Financeiro|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Fino|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Firmeza|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Fita Cassete|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Flash da câmera|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Flauta|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Flexível|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Flor|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Fofinho|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Fofoca|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Fogo|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Foguete|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Fome|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Fonte de água|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Fora|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Formulário|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Forte|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Fortemente picante|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Força|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Fraco|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Freio|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Frio|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Fruta|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Funeral|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Função|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Futebol|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Futuro|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Física|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Galo|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Gangorra|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Garagem|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Garfo|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Garganta|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Garoto (menino)|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Garrafa|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Garrafa de vinho|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Gato|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Gay|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Geração|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Geração atrás|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Giz|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Glória|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Golfe|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Gorila|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Gostar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Gosto (sabor)|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Gotejamento|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Governo|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Graduado|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Gramática|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Grande (enorme)|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Grande sucesso|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Gravata|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Gravata (borboleta)|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Gravação de Fita Casssete|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Gritar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Grosseiro|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Grosso|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Grávida|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Guarda-chuva|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Guerra|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Guitarra|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Habilidade|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Helicóptero|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|História|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Homem|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Honesto|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Honra|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Hora|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Hospital|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Humilde|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Ideia|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Ideia igual|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Identificar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Identificar documento|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Idoso|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Ignorar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Igreja|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Igual (similar)|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Imagem|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Imaginar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Imaturo|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Imoral|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Imparcial (neutro)|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Implorar (pedir)|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Importante|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Impossível|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Impressionar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Impressões digitais|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Imprimir|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Impulso (Desejo)|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Incômodo|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Independente|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Individual|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Indústria|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Inferno|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Inocente|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Inquieto (agitado)|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Inseto|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Instituição|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Instituto|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Insulto|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Interação social|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Interessante (atraente)|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Interesse|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Internet|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Interpretar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Interruptor|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Intervalo (pra descanso)|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Investir|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Ir|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Ir embora (partir)|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Ir pra casa|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Irmã|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Isolado|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Jacaré|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Janela|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Jantar (banquete)|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Jardim de infância|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Jarro|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Jejum (abstinência)|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Joalheria|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Jogar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Jogar basquetebol|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Jogar futebol|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Jogo|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Jogo de damas|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Jovem|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Judeu|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Juiz|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Juntos|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Lado|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Lagarta|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Lagarto|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Lançar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Laranja|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Lavar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Lavar as mãos|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Lavar o rosto|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Lavar prato|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Legenda|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Legislatura|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Leite|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Leitura|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Leitura labial|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Lembrar (ter em mente)|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Lembre-se|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Lento|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Leste|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Letra A|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Letra B|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Letra D|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Letra E|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Letra F|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Letra G|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Letra H|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Letra I|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Letra J|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Letra K|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Letra L|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Letra M|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Letra N|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Letra P|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Letra Q|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Letra R|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Letra S|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Letra T|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Letra U|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Letra V|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Letra W|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Letra X|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Letra Y|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Letra Z|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Levar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Leão|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Licença|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Ligar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Ligar algo|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Limite|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Linha|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Liso (sem dinheiro)|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Lista|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Livra-se|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Livrar-se de|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Livre|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Livro|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Lobo|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Local|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Loiro|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Longe|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Longo|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Lotado|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Louco|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Lua|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Lugar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Luta|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Luvas|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Luz|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Luz do sol|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Lábia|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Lápis|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Lésbica|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Língua (idioma)|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Macaco|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Machucar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Macio|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Maconha|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Madeira|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Magia|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Maior|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Maioria|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Mais|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Mais ainda|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Mais antigo|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Mais do que|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Mais ou menos|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Mal entendido|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Mala de Viagem|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Mamilos|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Mandíbula|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Manga curta (de camisa)|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Manhã|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Manteiga|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Manter (guardar)|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Mar (oceano)|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Maravilhado|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Marrom|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Martelo|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Mas|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Mastigar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Matar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Matemática|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Material|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Mau cheiro|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Maçã (rosto)|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Medicamento|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Medicina|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Meia-noite|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Meias|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Meio|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Meio-dia|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Melhor|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Melhor amigo|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Melhorar um pouco mais|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Melância|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Memorizar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Menina|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Menor|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Menos|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Menstruar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Mergulho|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Mesma idade|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Mesmo tempo|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Metal|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Metrô|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Microfone|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Mil|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Milho|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Milhão|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Minuto|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Misturar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Mochila|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Moeda|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Molhado|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Montanha|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Moral|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Morango|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Morar junto|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Mordida (picada)|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Morrer (falecer)|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Motivar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Motivo|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Motocicleta|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Motor|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Movimento|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Mudar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Muito|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Muito rápido|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Muito tempo atrás|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Mulher|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Mundo|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Museu|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Máquina|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Máquina de lavar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Máscara|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Máximo|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Mãe|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Mãos|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Médico (doutor)|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Música|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Nada|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Nadar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Namorar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Nariz|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Nariz escorrendo|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Nascer|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Nascer do sol|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Natal|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Nativo|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Necessário|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Negativo|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Negligenciar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Negligente|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Nervoso|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Noite|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Nome|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Nomear|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Norte|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Nove|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Novo|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Nu|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Nunca|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Nuvem de chuva|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Não|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Não poder|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Não é problema meu|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Número|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|O dia todo|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Obeso|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Objetivo|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Obrigado|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Obrigação|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Obscuro|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Observar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Ocupado|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Oeste|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Oficina|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Oi|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Olho|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Onde|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Ondulação|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Ontem|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Opinião|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Opção|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Orar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Organização|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Orgulhoso|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Orientar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Osso|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Outro|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Ouvir|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Ovelha|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Paciente (conformado)|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Pagamento|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Pai|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Paixão|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Palestra|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Palmada|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Papel|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Para baixo|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Para sempre|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Parabéns|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Paralelo|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Paranóia|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Parar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Parecer|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Parede|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Parentesco|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Passado|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Passar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Passeio|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Passo|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Patins|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Pato|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|País|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Pedir|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Pedir algo emprestado|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Pegar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Peixe|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Pele|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Pente|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Pequeno|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Perceber|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Percurso|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Perder a competição|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Perder peso|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Perfeito|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Perfume|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Perigo|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Permitir|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Perspectiva|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Pertencer|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Perto|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Período|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Período de tempo|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Pesado|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Pesquisar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Pessoa|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Pessoa doente|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Pessoa encantadora|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Pessoa famosa|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Pessoa malvada|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Piano|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Picante|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Piedade|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Piedoso|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Pintura|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Pior|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Pipoca|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Pirata|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Piscar os olhos|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Pizza|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Plástico|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Pobre|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Podar árvore|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Poder|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Poderoso|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Poema|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Polegar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Policial|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Política|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Ponta pé|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Ponte|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Por favor|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Por que|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Porcentagem|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Porco|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Porta Corrediça|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Portanto|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Portão|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Pouco|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Praia|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Prata|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Predizer|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Preencher|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Pregar a palavra|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Preguiçoso|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Preocupação|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Presente|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Presidente|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Pressa|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Pressão|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Prestar atenção|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Preto|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Preço|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Prima|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Primo|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Princesa|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Principal|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Prioridade|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Problema|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Procurar por|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Profissão|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Profundo|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Programa|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Progresso|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Proibir (vetar)|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Projeto|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Promessa|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Pronome|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Pronto|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Prosseguir|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Protestante|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Protesto|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Provar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Prática|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Prédio|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Príncipe|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Próprio lugar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Próximo|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Psicologia|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Psiquiatra|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Pulmões|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Pulo|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Pulsar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Pulseira|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Páscoa|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Pássaro|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Pão|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Pé|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Péssimo|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Pênis|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Pêssego|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Pôr do sol|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Pôr o anel|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Quadrado|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Qual|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Qualquer|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Quando|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Quantos|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Quarta-feira|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Quarto de dormir|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Que|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Quebrar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Queda de energia|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Queixo|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Quem|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Quente|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Quer|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Quinta-feira|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Química|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Rainha|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Ranzinza|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Raposa|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Raspar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 0,
      "incorrect_against_declared_label": 1,
      "predicted_sign_activity_count": 0,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 1,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Rato|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Razão|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Real|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Reciclar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Reclamação|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Recuperar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Recusar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Rede|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Regata (camisa)|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Regular|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Rei|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Rejeitar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Relativo|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Relatório|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Relação|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Religião|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Relâmpago|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Remover|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Reprovado|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Resistente|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Respeito|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Respirar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Responsabilidade|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Resposta|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Restaurante|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Resultado|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Resumir|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Retardado Mental|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Retorno|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Reunião|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Revista|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Revisão|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Rezar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Rico|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Rigoroso|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Rir (gargalhar)|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Risadinha|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Roda|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Rodovia|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Rosa|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Rosquinha (de massa frita)|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Roubar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Roxo|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Ruim|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Rumo (direção)|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Ruído|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Rápido|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Rã (sapo)|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Saber|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Sabão|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Saciado|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Saco de lixo|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Sacudir|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Saia|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Sair|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Sal comum|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Salada|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Salsicha|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Salto pra frente|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Salvar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Sanduíche|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Sangue|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Sapato|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Sarampo|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Sarcasmo|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Sarda|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Satisfação Pessoal|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Se|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Se afaste|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Se casar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Se foi (já era)|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Se gabar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Seco (árido)|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Secretária|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Secretário|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Segredo|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Seguir|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Segunda vez|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Segunda-feira|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Seguro|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Seios|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Selo|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Sem Problemas|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Sem emoção|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Sementes de plantas|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Semestre|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Sempre|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Semáforo|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Sensível (delicado)|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Sentar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Sentença|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Sentir|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Separado|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Serpente|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Serviço|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Sexo|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Sexta-feira|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Show|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Sim|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Simples|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Simplificar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Sino|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Sistema|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Situação|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Sobrancelha|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Sobre|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Sobrinha|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Sobrinho|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Sociedade|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Soco|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Sofrer|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Sol|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Soletrar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Solicitação|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Soltar gases|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Solteiro|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Solto|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Sonho|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Sopa|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Sorriso|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Sorteio|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Sortudo|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Sorvete|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Sozinho|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Suave|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Substituir|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Subtrair|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Sucesso|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Suficiente|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Sugerir|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Sujo|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Sul|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Sumir|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Suor|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Superficie lisa|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Superfície plana|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Superior|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Supervisionar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Surdo|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Surgir|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Surpresa|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Suspeito|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Suspender (interrromper)|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Sussurro|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Sutiã|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Sábado|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Sério|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Símbolo|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Tabela|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Talvez|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Tamanho|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Também|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Tarde|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Tatuagem|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Teimoso|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Telefone|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Telescópio|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Temperatura|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Tempo|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Tentado|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Teoria|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Ter|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Terminar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Termômetro|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Terra (planeta)|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Testa|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Teste|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Tigre|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Tintura|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Tipo (espécie)|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Tirar foto|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Tirar proveito|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Toalha|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Tocar o coração|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Toda quarta-feira|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Toda quinta-feira|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Toda segunda-feira|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Toda semana|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Toda sexta-feira|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Toda terça-feira|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Todo Sábado|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Todo dia|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Todos|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Tomada|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Tomar conta de|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Tomar notas|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Tomate|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Tonto (confuso)|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Topo|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Toque|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Tornar-se gordo|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Torneio|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Torrada|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Tosse|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Total|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Trabalho Social|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Tradição|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Traduzir|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Transbordar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Trapacear|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Travesseiro|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Trazer|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Trem|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Tribunal|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Triste|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Troféu|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Tromba|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Tubo|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Tudo certo|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Técnico|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Tímido|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Título|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Tórax|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Um|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Uma semana|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Uma vez|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Universidade|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Universo|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Urgente|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Urso|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Use língua de sinais|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Uso|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Uvas|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Vaca|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Vagina|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Vai|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Vamos|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Vapor|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Vassoura|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Vazio|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Veado|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Veia|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Vela|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Vencer|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Vender|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Venha|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Vento|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Ver|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Verde|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Vergonha|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Verificar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Verme|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Vermelho|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Verão|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Vestido|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Veto|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Vice-presidente|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Vingança|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Vinho|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Vinte|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Vinte e dois|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Vinte e um|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Violino|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Virar a página|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Virgem|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Virgem Maria|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Visita|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Visualizar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Viver|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Voar de avião|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Vocabulário|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Volta|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Volêi|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Vomitar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Voto|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Voz|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Xampu|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Xingar|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Zero|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Zíper|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|e-mail|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|À noite toda|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|À tarde toda|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Às vezes|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Água|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Água congelada|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Álcool|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Área|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Árvore|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Óculos|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Ódio|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Óleo|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Última|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    },
    "v-librasil-raw|Última semana|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": {
      "n": 1,
      "correct_against_declared_label": 1,
      "incorrect_against_declared_label": 0,
      "predicted_sign_activity_count": 1,
      "weak_label_false_positive_candidates": 0,
      "preliminary_positive_false_negative_candidates": 0,
      "interpretation": "Per original source action/class label; not gold-reference error rates."
    }
  },
  "abstention_curve_by_source_and_reliability": {
    "HMDB51|WEAK_NEGATIVE_CANDIDATE": [
      {
        "n": 458,
        "validation_margin_quantile": 0.0,
        "exploratory_margin_cutoff": 0.2132146656513214,
        "validation_coverage": 1.0,
        "validation_conditional_error_on_declared_labels": 0.024017467248908297,
        "heldout_test_n": 413,
        "heldout_test_coverage_at_validation_cutoff": 1.0,
        "heldout_test_conditional_error_at_validation_cutoff": 0.01210653753026636,
        "label_interpretation": "Por fonte/confiabilidade; apenas diagnóstico sob rótulos disponíveis, sem calibração científica."
      },
      {
        "n": 458,
        "validation_margin_quantile": 0.1,
        "exploratory_margin_cutoff": 0.9562948346138,
        "validation_coverage": 0.8995633187772926,
        "validation_conditional_error_on_declared_labels": 0.007281553398058249,
        "heldout_test_n": 413,
        "heldout_test_coverage_at_validation_cutoff": 0.9152542372881356,
        "heldout_test_conditional_error_at_validation_cutoff": 0.002645502645502673,
        "label_interpretation": "Por fonte/confiabilidade; apenas diagnóstico sob rótulos disponíveis, sem calibração científica."
      },
      {
        "n": 458,
        "validation_margin_quantile": 0.2,
        "exploratory_margin_cutoff": 0.9814699292182922,
        "validation_coverage": 0.7991266375545851,
        "validation_conditional_error_on_declared_labels": 0.008196721311475419,
        "heldout_test_n": 413,
        "heldout_test_coverage_at_validation_cutoff": 0.7893462469733656,
        "heldout_test_conditional_error_at_validation_cutoff": 0.0030674846625766694,
        "label_interpretation": "Por fonte/confiabilidade; apenas diagnóstico sob rótulos disponíveis, sem calibração científica."
      },
      {
        "n": 458,
        "validation_margin_quantile": 0.3,
        "exploratory_margin_cutoff": 0.9996041059494019,
        "validation_coverage": 0.6986899563318777,
        "validation_conditional_error_on_declared_labels": 0.009375000000000022,
        "heldout_test_n": 413,
        "heldout_test_coverage_at_validation_cutoff": 0.6924939467312349,
        "heldout_test_conditional_error_at_validation_cutoff": 0.0034965034965035446,
        "label_interpretation": "Por fonte/confiabilidade; apenas diagnóstico sob rótulos disponíveis, sem calibração científica."
      },
      {
        "n": 458,
        "validation_margin_quantile": 0.4,
        "exploratory_margin_cutoff": 0.9999996423721313,
        "validation_coverage": 0.6048034934497817,
        "validation_conditional_error_on_declared_labels": 0.010830324909747335,
        "heldout_test_n": 413,
        "heldout_test_coverage_at_validation_cutoff": 0.5980629539951574,
        "heldout_test_conditional_error_at_validation_cutoff": 0.0,
        "label_interpretation": "Por fonte/confiabilidade; apenas diagnóstico sob rótulos disponíveis, sem calibração científica."
      },
      {
        "n": 458,
        "validation_margin_quantile": 0.5,
        "exploratory_margin_cutoff": 1.0,
        "validation_coverage": 0.5873362445414847,
        "validation_conditional_error_on_declared_labels": 0.01115241635687736,
        "heldout_test_n": 413,
        "heldout_test_coverage_at_validation_cutoff": 0.576271186440678,
        "heldout_test_conditional_error_at_validation_cutoff": 0.0,
        "label_interpretation": "Por fonte/confiabilidade; apenas diagnóstico sob rótulos disponíveis, sem calibração científica."
      }
    ],
    "minds-libras-raw|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": [
      {
        "n": 100,
        "validation_margin_quantile": 0.0,
        "exploratory_margin_cutoff": 0.033864617347717285,
        "validation_coverage": 1.0,
        "validation_conditional_error_on_declared_labels": 0.35,
        "heldout_test_n": 100,
        "heldout_test_coverage_at_validation_cutoff": 1.0,
        "heldout_test_conditional_error_at_validation_cutoff": 0.0,
        "label_interpretation": "Por fonte/confiabilidade; apenas diagnóstico sob rótulos disponíveis, sem calibração científica."
      },
      {
        "n": 100,
        "validation_margin_quantile": 0.1,
        "exploratory_margin_cutoff": 0.22733856737613678,
        "validation_coverage": 0.9,
        "validation_conditional_error_on_declared_labels": 0.3222222222222222,
        "heldout_test_n": 100,
        "heldout_test_coverage_at_validation_cutoff": 1.0,
        "heldout_test_conditional_error_at_validation_cutoff": 0.0,
        "label_interpretation": "Por fonte/confiabilidade; apenas diagnóstico sob rótulos disponíveis, sem calibração científica."
      },
      {
        "n": 100,
        "validation_margin_quantile": 0.2,
        "exploratory_margin_cutoff": 0.4453849494457245,
        "validation_coverage": 0.8,
        "validation_conditional_error_on_declared_labels": 0.30000000000000004,
        "heldout_test_n": 100,
        "heldout_test_coverage_at_validation_cutoff": 1.0,
        "heldout_test_conditional_error_at_validation_cutoff": 0.0,
        "label_interpretation": "Por fonte/confiabilidade; apenas diagnóstico sob rótulos disponíveis, sem calibração científica."
      },
      {
        "n": 100,
        "validation_margin_quantile": 0.3,
        "exploratory_margin_cutoff": 0.5784929394721985,
        "validation_coverage": 0.7,
        "validation_conditional_error_on_declared_labels": 0.30000000000000004,
        "heldout_test_n": 100,
        "heldout_test_coverage_at_validation_cutoff": 1.0,
        "heldout_test_conditional_error_at_validation_cutoff": 0.0,
        "label_interpretation": "Por fonte/confiabilidade; apenas diagnóstico sob rótulos disponíveis, sem calibração científica."
      },
      {
        "n": 100,
        "validation_margin_quantile": 0.4,
        "exploratory_margin_cutoff": 0.641019880771637,
        "validation_coverage": 0.6,
        "validation_conditional_error_on_declared_labels": 0.31666666666666665,
        "heldout_test_n": 100,
        "heldout_test_coverage_at_validation_cutoff": 1.0,
        "heldout_test_conditional_error_at_validation_cutoff": 0.0,
        "label_interpretation": "Por fonte/confiabilidade; apenas diagnóstico sob rótulos disponíveis, sem calibração científica."
      },
      {
        "n": 100,
        "validation_margin_quantile": 0.5,
        "exploratory_margin_cutoff": 0.7272172570228577,
        "validation_coverage": 0.5,
        "validation_conditional_error_on_declared_labels": 0.36,
        "heldout_test_n": 100,
        "heldout_test_coverage_at_validation_cutoff": 1.0,
        "heldout_test_conditional_error_at_validation_cutoff": 0.0,
        "label_interpretation": "Por fonte/confiabilidade; apenas diagnóstico sob rótulos disponíveis, sem calibração científica."
      }
    ],
    "v-librasil-raw|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE": [
      {
        "n": 1353,
        "validation_margin_quantile": 0.0,
        "exploratory_margin_cutoff": 0.27466726303100586,
        "validation_coverage": 1.0,
        "validation_conditional_error_on_declared_labels": 0.0007390983000739038,
        "heldout_test_n": 1349,
        "heldout_test_coverage_at_validation_cutoff": 0.9992587101556709,
        "heldout_test_conditional_error_at_validation_cutoff": 0.002225519287833877,
        "label_interpretation": "Por fonte/confiabilidade; apenas diagnóstico sob rótulos disponíveis, sem calibração científica."
      },
      {
        "n": 1353,
        "validation_margin_quantile": 0.1,
        "exploratory_margin_cutoff": 0.9759712219238281,
        "validation_coverage": 0.8994826311899483,
        "validation_conditional_error_on_declared_labels": 0.0,
        "heldout_test_n": 1349,
        "heldout_test_coverage_at_validation_cutoff": 0.9065974796145293,
        "heldout_test_conditional_error_at_validation_cutoff": 0.0,
        "label_interpretation": "Por fonte/confiabilidade; apenas diagnóstico sob rótulos disponíveis, sem calibração científica."
      },
      {
        "n": 1353,
        "validation_margin_quantile": 0.2,
        "exploratory_margin_cutoff": 0.9876582622528076,
        "validation_coverage": 0.7997043606799704,
        "validation_conditional_error_on_declared_labels": 0.0,
        "heldout_test_n": 1349,
        "heldout_test_coverage_at_validation_cutoff": 0.8309859154929577,
        "heldout_test_conditional_error_at_validation_cutoff": 0.0,
        "label_interpretation": "Por fonte/confiabilidade; apenas diagnóstico sob rótulos disponíveis, sem calibração científica."
      },
      {
        "n": 1353,
        "validation_margin_quantile": 0.3,
        "exploratory_margin_cutoff": 0.9923025369644165,
        "validation_coverage": 0.6999260901699926,
        "validation_conditional_error_on_declared_labels": 0.0,
        "heldout_test_n": 1349,
        "heldout_test_coverage_at_validation_cutoff": 0.7575982209043736,
        "heldout_test_conditional_error_at_validation_cutoff": 0.0,
        "label_interpretation": "Por fonte/confiabilidade; apenas diagnóstico sob rótulos disponíveis, sem calibração científica."
      },
      {
        "n": 1353,
        "validation_margin_quantile": 0.4,
        "exploratory_margin_cutoff": 0.9949166178703308,
        "validation_coverage": 0.6001478196600147,
        "validation_conditional_error_on_declared_labels": 0.0,
        "heldout_test_n": 1349,
        "heldout_test_coverage_at_validation_cutoff": 0.6931060044477391,
        "heldout_test_conditional_error_at_validation_cutoff": 0.0,
        "label_interpretation": "Por fonte/confiabilidade; apenas diagnóstico sob rótulos disponíveis, sem calibração científica."
      },
      {
        "n": 1353,
        "validation_margin_quantile": 0.5,
        "exploratory_margin_cutoff": 0.9964752197265625,
        "validation_coverage": 0.500369549150037,
        "validation_conditional_error_on_declared_labels": 0.0,
        "heldout_test_n": 1349,
        "heldout_test_coverage_at_validation_cutoff": 0.6226834692364714,
        "heldout_test_conditional_error_at_validation_cutoff": 0.0,
        "label_interpretation": "Por fonte/confiabilidade; apenas diagnóstico sob rótulos disponíveis, sem calibração científica."
      }
    ]
  },
  "gold_reference_fpr_fnr": "NOT_ESTIMABLE: no independently reviewed specialist reference subset is available"
}
```

## Limitations and release status

The data sources remain domain-confounded and label reliability is limited. Landmark handedness may invert for mirrored videos, pose projection emitted a non-square `NORM_RECT` warning in smoke checks, and probability margins are uncalibrated. No readiness thresholds or score are defined. Do not publish the weights until upstream dataset terms and artifact redistribution rights are reviewed.

Model weights: `signing-activity-experimental-20261208T131500Z-full-v2-r2.joblib`. Full provenance and environment metadata: `signing-activity-experimental-20261208T131500Z-full-v2-r2.json`. Test predictions: `heldout-predictions-20261208T131500Z-full-v2-r2.csv`.
