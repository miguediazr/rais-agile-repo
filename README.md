# RAIS-Agile: Data and Analysis Code

Replication package for the paper *"RAIS-Scrum: Integrating the Scrum Agile Framework into a Product-Based Learning Strategy for Engineering Education. A Robotics Course Case Study"*
(Díaz-Rodríguez, Becerra, & Araujo-Gómez).

This repository contains the anonymized data and analysis scripts needed to reproduce the
quantitative results reported in the paper: the perception-questionnaire reliability
statistics (Table 3, Cronbach's alpha), the task-completion/on-time-delivery statistics
(Table 4), and the sprint-timeline analysis (Section 4.2 / Section 5.3).

## Repository structure

```
rais-agile-repo/
├── data/
│   ├── raw/              # (empty placeholder — original, non-anonymized exports are
│   │                        NOT stored in this repository; see note below)
├── ethic/                #CDCHTA ethical principles
│   ├── Aval_CDCHT_anonimizado.pdf   (letter from CDCHTA evaluating the ethical principles behind the study)
├── forms/                #forms filled by students
│   ├── Coevaluacion_iteraciones_anonimizado.pdf (Google Form survey for coevaluation)
│   ├──Consentimiento_formulario_anonimizado.pdf (Google Form survey for informed consent)
│   └── anonymized/       # anonymized data used by the analysis scripts
│       ├── group1_trello_anonymized.json      # Company 1 (ALIA-II) Trello board export
│       ├── group2_trello_anonymized.json      # Company 2 (Brocox) Trello board export
│       ├── classroom_anonymized.json          # Google Classroom export (course structure,
│       │                                        assignments, announcements)
│       ├── retrospective_survey_responses.csv # 17-item end-of-course perception survey (n=8)
│       └── grades_anonymized.csv              # final grades (0-20 scale), aggregate only
│       ├── qualitative_coding_independent_researcher.xlsx          # qualitative coding used to produce Table 8 
├── notebooks/              # Google Colab notebooks (.ipynb) produced by each company for
│                              Sprints 2-7 (Sprint 1 involved no code, only conceptual
│                              design/sketching — see paper Table 1). Screened for personal
│                              names/emails in both cell content and notebook metadata;
│                              none found. Filenames follow the pattern
│                              "<OrdinalSprintName>_Iteracion_grupo_<1|2>.ipynb"; two
│                              filenames were normalized from the original export (a
│                              mojibake-encoded accent and a typo) for consistency.
├── scripts/
│   ├── 01_cronbach_alpha.py     # reproduces Table 3 reliability statistics
│   ├── 02_task_completion.py    # reproduces Table 4 (on-time vs. late delivery)
│   └── 03_sprint_timeline.py    # reproduces the planned-vs-actual sprint timeline
├── figures/               # (empty placeholder for regenerated figures)
├── requirements.txt
└── README.md
```

## Reproducing the results

```bash
python3 -m venv venv
source venv/bin/activate         # on Windows: venv\Scripts\activate
pip install -r requirements.txt

cd scripts
python3 01_cronbach_alpha.py     # -> Cronbach's alpha = 0.79 (17 items), 0.585 (Q1-Q10, exploratory)
python3 02_task_completion.py    # -> Table 4: on-time/late task counts per sprint and company
python3 03_sprint_timeline.py    # -> planned vs. effective sprint week, total course overrun
```

Each script is self-contained, documented with a module-level docstring explaining its
method, and reads only from `data/anonymized/`.

## Data and privacy

The original data sources — Trello board exports, the Google Classroom export, and the
official grade registry — contain students' full names, email addresses, and (for the
Classroom export) free-text comments and submissions that in a few cases included
identifying information such as personal LinkedIn profile links. **None of that raw,
identifiable data is included in this repository.**

Anonymization was performed as follows:
- Every student is referred to only by a stable pseudonymous ID (`Student_01`
  through `Student_08`), consistent across all three data sources (Trello boards,
  Classroom export, and grades).
- Instructors (who are named co-authors of the paper and therefore not anonymous in
  that context) are referred to as `Instructor_1`-`Instructor_4` in the underlying data
  files for consistency, even though their identity is disclosed in the paper itself.
- All email addresses were removed.
- Links to external personal profiles (LinkedIn, Facebook, Instagram) embedded in
  free-text submissions were redacted.
- The perception survey (`retrospective_survey_responses.csv`) was anonymous by design
  at the point of collection (respondents are labelled "Student 1"-"Student 8" with no
  link retained to their Trello/Classroom identity), consistent with the paper's
  methodology (Section 3.2) and its stated limitation that individual-level linkage
  between grades, process data, and perception responses is not possible (Section 5.3).
- Grades are reported only as a simple aggregate table (`grades_anonymized.csv`),
  omitting the original registry's cédula/ID numbers.

Despite this automated anonymization pass, the Google Classroom export in particular
contains substantial free-text content (student comments, assignment submissions) that
carries a higher residual re-identification risk than the more structured Trello and
survey data. **A manual human review of `classroom_anonymized.json` is recommended
before this repository is made public**, in addition to the automated scrubbing already
applied.

## Known data-quality notes

- The raw Trello list names for two of the seven sprints ("Iteracion 6" / "Iteracion 7")
  were found, on inspection, to be inconsistently ordered relative to their actual
  content. This was resolved by cross-referencing task content against the students'
  public e-portfolios and Colab notebooks (see paper, Section 2.3); `03_sprint_timeline.py`
  documents and applies this correction explicitly rather than trusting the raw list
  label. Scripts `02_task_completion.py`, which sources sprint identity from the same
  raw labels for its per-sprint breakdown, inherits this same caveat for Sprints 6-7.
- The Trello-derived task-completion counts reflect a single export snapshot rather
  than a continuous log through the course's conclusion (paper, Section 5.3,
  limitation 6); tasks confirmed as submitted through the course's parallel Google
  Classroom channel are counted as completed/on-time even where no corresponding
  Trello timestamp exists.

## Citation

If you use this data or code, please cite the paper (full citation to be added upon
publication).

## License

Code: MIT License (see below). Data: not yet licensed for reuse pending completion of
student consent (see [Data and privacy](#data-and-privacy)); this will be revisited
once the repository is made public.
