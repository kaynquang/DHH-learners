# ECEI 2027 paper: changelog

## v0.1 (2026-11-03)
- New short version (8 pages incl. references) from the long IEEE version `../ieee_long/v1`, in the MDPI template (class option `engproc`).
- Kept: abstract, introduction, related work (shortened), system design, three assessment routes, L2-ARCTIC fricative results, CoG AUC table, limitations, planned user evaluation.
- Cut or condensed (still in `ieee_long/v1`): stop/context-leakage sections and figures, Table of 8 sounds, researcher-app figure, GOP verdict table (now one sentence), full per-sound tables, extra related work.
- Open items: department, corresponding e-mail, funding, ethics, author contributions (all red `\tbd{}`); CAPT/GOP/UDL references; check page limit and template rules with the organisers; stand-in blank logos replace the MDPI EPS logos (no Ghostscript here).

## v0.2 (2026-11-03), reader-oriented pass, 8 pages
- Read the PDF page by page as a reader. Added what a reader needs: a short note on how to read Fig. 1, a sentence before Table 1 saying what it shows, a plain "A good route has a low FR and a high Det." line, and a lead sentence for each Discussion paragraph (Main finding / Design questions / Limitations).
- Section 5 restructured as question, evidence, so-what: 5.1 fricatives (Table 2), 5.2 other sounds and the replaced probes (numbers moved from a dense list into prose, with the GOP counts and the clear statement that they are not accuracy), 5.3 live cues (Table 3, with "AUC 0.5 is chance" in the caption).
- Fig. 1 redrawn larger and extended into the margin; Fig. 2 reduced to two readable panels (home, lesson result); Fig. 3 smaller; figures now float instead of leaving gaps.
- Cut to stay at 8 pages: GOP count table, "other contrasts" table, Functional-checks subsection (one sentence kept in Discussion), shortened related work, references abbreviated.
- Note: `v0.1` was edited after it was created (it is the first version of this session's work, not a frozen copy); treat `v0.2` as the reference. Open items unchanged (all red TBD, CAPT/GOP/UDL references, page limit and template to confirm with the organisers).

## v0.3 (2026-11-03), IMRAD structure (MDPI order)
- 1 Introduction (1.1 Background, 1.2 Related Work, 1.3 The Present Study); 2 Materials and Methods (system and learner workflow, recording and live guidance, lip cues/Sound Check/data handling, the three assessment routes, evaluation design); 3 Results (fricatives, other sounds, live cues); 4 Discussion (main finding, design questions, limitations, planned user evaluation); 5 Conclusions.
- Moved the evaluation protocol (evidence types, metrics) out of the old "Technical Evaluation and Results" into Methods; "Planned User Evaluation" is now a paragraph of the Discussion. Roadmap sentence uses labels, not fixed numbers. Still 8 pages.
- v0.2 left as it was (previous structure).
- Author info: Hui-Kai Su, Department of Electrical Engineering, NFU, hksu@nfu.edu.tw (given by the user 2026-11-03); departments of the other two authors still to confirm.
- Affiliations: K.P. and Q.N. at HUFLIT (Vietnam), H.-K.S. at NFU Electrical Engineering (given by the user). The earlier acknowledgement/funding line (FTIP, NFU) still to be reviewed.
- Departments: K.P. Foreign Languages, Q.N. Information Technology (HUFLIT); wording of department names is the assistant's, to confirm.
## v0.4 (2026-11-03): Table 1 reformatted (left-aligned, row rules, narrower columns); copied from v0.3.
- v0.4: removed the running header (Version ... submitted to) and DOI footer (AtBeginDocument override in main.tex); back to 8 pages.

## v0.5 (2026-11-03): line numbers removed (
olinenumbers after egin{document}; MDPI 'submit' adds them by default). Put them back if the organisers ask for a review copy with line numbers. Copied from v0.4.

## v0.6 (2026-11-26): toward the 6-page limit, teacher review added, references completed. Copied from v0.5.
- Length: v0.5 is 8 pages (counted with pypdf); ECEI allows 6 (the user, 2026-11-26). Body text cut by about 13% and Fig. 3 (live guidance) removed: shorter Background, Related Work and Present Study; recording, lip-cue/Sound Check and learner-workflow paragraphs condensed; /tʃ/ lamp details, the per-sound GOP counts (only /b/ kept) and the /tʃ/ rise-time AUCs dropped (all still in `../ieee_long/v1`); shorter Fig. 1 caption. NOT BUILT: no LaTeX on this machine; build with `latexmk -pdf main.tex` or on Overleaf and check that it is 6 pages. If it is still over, next cuts: Table 3 into one sentence, or Related Work to three sentences.
- Planned user evaluation: now starts with a teacher review as the user described it (2026-11-26): each teacher meets a researcher in an individual Google Meet session, gets a short demonstration, uses the prototype with the eight words and judges its suitability for teaching English to DHH learners, the accuracy and clarity of the illustrations, lip steps, tips and lesson order, the clarity of the three-level verdict and live displays, and the usefulness of measures and tips (from the long paper's Expert Review and Teacher Strand). Number of teachers, recruitment, questionnaire and coding left as TBD. The learner strand follows. Evaluation design (iv) and Conclusions point to it.
- "Local" removed: the back end and storage are no longer called local (the app is also hosted; docs/deploy/DEPLOY.md).
- References: full author lists for bu2021 and zhao2018; DOIs for bu2021, neri2006 and truong2005; pages for truong2005 (1345-1348, Crossref). No page range found for neri2006, so the DOI is given instead. Checked on the web 2026-11-26.
- Line 1 comment now says version 0.6.
- Not changed (the user's choice): abstract (about 195 words), author departments and the FTIP/NFU funding line; the other red TBDs.
- Built 2026-11-26 with Tectonic 0.17.0 (installed at %LOCALAPPDATA%\Programs\tectonic) from a copy in which mdpi.cls points to the `-eps-converted-to.pdf` logos (Tectonic cannot read EPS; the files in this folder are unchanged). Result: 8 pages. Tectonic gives one page more than the earlier pdflatex build (v0.5: 9 pages with Tectonic, 8 with pdflatex), so v0.6 is probably about 7 pages with pdflatex: still over 6.

## v0.7 (2026-11-26): skeleton for an expert review with five experts (all results TBD). Copied from v0.6.
- The user plans an expert review with five experts in individual Google Meet sessions (2026-11-26). Added 2.6 Expert Review (method: experts, session, criteria, scale, theme coding; ratings reported as median and range, no statistical tests), 3.4 Expert Review (text and Table 4 with four criteria, median and range), a Discussion paragraph "Expert review" replacing "Planned user evaluation" (the learner strand stays as the next step), one TBD sentence each in the abstract and Conclusions, Evaluation Design (iv) and the roadmap sentence updated, and IRB/informed consent TBDs for the experts. The four criteria are the ones the user and the long paper named; their wording as rating statements is the assistant's.
- Abstract: "against 0.92 for the offline measure" dropped to stay at about 199 words once the TBD sentence holds about ten words.
- Built with Tectonic (same method as v0.6): 8 pages. Overfull line in the bu2021 reference (long DOI), 8.6 pt.
- 2026-11-29: Lip Cues/Sound Check paragraph: "keeps no audio of the child" replaced: the learner app keeps no audio unless saving is switched on (only with the parents' agreement), and then the latest attempt at each word, which a teacher can open and delete (app change METHOD_NOTES 8c.cg). The long IEEE draft (`ieee_long/v1`, Data Handling) still says it does not keep the child's audio. Rebuilt with Tectonic: 8 pages.
