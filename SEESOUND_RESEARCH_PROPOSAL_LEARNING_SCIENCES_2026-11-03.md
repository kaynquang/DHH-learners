# From Seeing to Doing: Scalable Visual Tutorials for English Consonant Learning
## SeeSound — revised core research proposal for MA Learning Sciences

**Applicant:** Pham To Tuan Kiet  
**Working draft:** 3 November 2026  
**Potential supervisory alignment:** Maria Cutumisu / Adam Dubé, McGill University  
**Status:** New proposal text drafted with AI assistance for applicant review. Research procedures below are proposed, not completed or approved. Supervisor availability, recruitment agreements, sample size and institutional requirements remain to be confirmed.

## Proposal at a glance

![SeeSound research overview: current eight-sound prototype, proposed visual tutorial architecture, broader consonant coverage and learner evaluation](proposal_assets/SeeSound_Proposal_Overview.png)

**Figure 1.** Current progress and proposed research programme. Solid green panels show current implementation and reported dissemination plans; dashed panels show the proposed tutorial architecture, expansion and evaluation. The graphic is an authoring aid created for this proposal, not an empirical result. Editable vector and print versions are supplied in `proposal_assets/` as SVG and PDF.

## 1. Project vision

A pronunciation tutorial should help a learner work out how to produce a sound, attempt the movement, interpret what happened, and decide what to try next. For deaf and hard-of-hearing (DHH) learners, instructions that depend on hearing a model or an error may be difficult to access. A visual demonstration can make part of the task available, but showing a mouth is only the beginning: the learner must understand which movement matters and how to put the steps together.

SeeSound aims to develop a broad, reusable system of visual tutorials for English consonants. Its ambition is to extend from the eight consonants in the existing prototype toward coverage of the English consonant inventory, with instructional adaptations for different articulatory demands and learner needs. The central contribution is a tutorial architecture that turns complex speech-production tasks into visible, actionable sequences. Automatic measurements support these sequences where evidence permits; they do not define the full educational experience.

The proposed research asks how this architecture can support both breadth of consonant coverage and meaningful learning. A tutorial that works for a sustained hiss may not work for a brief stop release, a nasal hum, or a tongue movement that cannot be seen by a camera. These differences offer an opportunity to investigate which instructional elements transfer across sound families and which require a distinct design.

## 2. Starting point: an implemented prototype

SeeSound already contains separate learner and researcher–teacher interfaces and lessons for /s/, /ʃ/, /f/, /p/, /b/, /m/, /n/ and /tʃ/. Depending on the lesson, learners encounter articulation illustrations, sequential frames, animated visual emphasis, a camera-based lip mirror, a target-mouth outline, live acoustic cues, recording controls, and feedback with opportunities to retry. The accompanying analytical interface supports inspection of recordings, measurements, recognition outputs and development logs.

These features provide a working platform for studying tutorials rather than a claim that their educational value has been established. Current differences between lessons are particularly important. Camera guidance measures visible lip movements, not tongue position. For /p/ and /b/, live step progression is based on lip movements; it does not verify the acoustic release. Sustained /s/ and /ʃ/ results currently reflect accumulated time within an acoustic region rather than successful completion of the entire consonant–vowel sequence. The prototype therefore needs clearer distinctions between a demonstrated action, an observed action, and a verified production.

Development notes report exploratory discrimination results for adult corpus speech, including pooled AUC 0.86 for the revised feature used in live /s/–/ʃ/ guidance on 7,104 tokens from four speakers. These results motivate particular visual cues; they do not establish accuracy across all consonants or learning effectiveness. The reported analyses require reproducibility checks before publication. No DHH learner evaluation has yet been completed.

### Current progress and planned dissemination — 3 November 2026

The application currently covers **eight English consonants: /s/, /ʃ/, /f/, /p/, /b/, /m/, /n/ and /tʃ/**. This implemented prototype is the starting point for the proposed expansion of visual tutorials across a broader range of consonants. Tutorial availability and technical implementation should be distinguished from educational validation.

The applicant **plans to present the current project at ECEI in Malaysia**. This is a planned dissemination activity reported by the applicant, not a claim of submission, acceptance or completed presentation. The edition, dates, venue and presentation status will be added when confirmed. This presentation is intended to communicate the current eight-sound prototype and technical development; the broader tutorial research and DHH learner evaluation remain proposed work.

## 3. Educational problem and proposed contribution

The project centres on the instructional work between watching a demonstration and producing a sound independently. A learner may recognise the target mouth shape yet miss the timing of a release; follow a moving indicator without understanding its meaning; or complete a sequence only while every prompt remains visible. The research will investigate these possibilities rather than assuming that visual access ensures learning.

The proposed tutorial architecture will organise a lesson around five instructional functions:

1. **Understand the target:** show what the sound involves, using accessible illustrations and concise instructions.
2. **Prepare the movement:** identify the relevant lip, tongue, airflow or voicing action and distinguish visible actions from hidden ones.
3. **Practise the components:** let learners rehearse difficult parts at a manageable pace, with selected feedback rather than every available indicator at once.
4. **Connect the sequence:** guide the transition from preparation to sound production and, where appropriate, to a following vowel or word.
5. **Try with reduced support:** progressively reduce prompts and check whether the learner can perform the task without continuously following the tutorial.

This five-function structure is a proposed extension and research framework; it is not a description of a completed adaptive system. In particular, adaptive step repetition, systematic fading and explanation checks will need to be designed and implemented.

The intended contribution is a tested set of principles for building accessible consonant tutorials across sound families, together with an expanded SeeSound library and evidence about how learners use its guidance.

### Theoretical foundations for the tutorial architecture

**Accessible speech instruction.** Ertmer and Goffman (2011) found differences in speech-production accuracy and variability between six young cochlear implant recipients and typically developing peers. This supports attention to individual production needs; it does not establish a single profile for DHH learners or directly address foreign-language instruction. In visual-acoustic speech training, Hitchcock et al. (2023) emphasise understanding the display, selecting suitable targets and providing appropriate practice guidance. Their tutorial focuses mainly on residual /r/ distortions, so its relevance here is instructional rationale rather than validation of SeeSound’s consonant coverage.

**Segmented demonstrations.** Mayer and Fiorella (2021) describe learner-paced segmentation as a way of managing the processing demands of complex multimedia explanations. SeeSound will test whether separating preparation, sound production and transition helps learners understand and execute a sequence. Applying segmentation to speech-movement tutorials is a research hypothesis. The associated modality principle favouring spoken explanations will not be assumed appropriate for DHH learners; communication channels must be accessible to participants.

**Scaffolding and fading.** van de Pol et al. (2010) identify contingency, fading and transfer of responsibility as central features of scaffolding. These concepts motivate support that responds to a learner’s difficulty and is gradually withdrawn. A fixed sequence of pictures alone would not establish contingent scaffolding. The proposed adaptive and fading functions therefore need implementation and evaluation before that claim can be made.

**Actionable feedback.** Hattie and Timperley (2007) distinguish feedback about goals, current performance and next steps, while noting that feedback effects depend on its form and circumstances. Tutorial messages will connect an observed difficulty to a feasible next action. Cutumisu and Schwartz (2021) also motivate examining learners’ feedback choices and revision behaviour. Their findings concern a digital design task beginning in middle school; they do not establish the same relationships in younger DHH learners or pronunciation practice.

**Educational interaction rather than activity alone.** Meyer et al. (2021) operationalised active, engaged, meaningful and socially interactive learning in an analysis of children’s apps. These dimensions will inform the design audit: a tap, animation or reward will not automatically count as a learning opportunity. This app-content study offers an evaluation framework, not evidence that adding particular features causes pronunciation gains.

**Learning beyond supported performance.** Maas et al. (2008) review practice and feedback principles in motor-speech learning, including the distinction between performance during practice and more durable learning. This motivates assessments without live cues and delayed retention measures. The review also cautions against universal prescriptions for feedback schedules; the proposed fading procedure will be tested rather than assumed superior for all learners and sounds.

## 4. Research questions

**RQ1 — Tutorial coverage and design.** Which instructional components can be shared across English consonants, and which must be adapted to differences in articulation, visibility, airflow, voicing and timing?

**RQ2 — Understanding and action.** How do DHH learners interpret tutorial illustrations, step sequences and feedback, and when do these cues lead to appropriate changes in their next attempt?

**RQ3 — Scaffolding and independence.** How does staged guidance, followed by reduced support, affect independent production and delayed retention compared with a complete visual demonstration followed by practice?

**RQ4 — Breadth and transfer.** To what extent do tutorial strategies learned for one consonant support learning of another consonant with related articulatory demands, and where does this transfer fail?

The working expectation is that explicit stages and opportunities to revisit a difficult action will support more purposeful practice. However, excessive prompts may divide attention or produce dependence. Both possibilities will be examined, including cases where additional tutorial elements do not help.

## 5. Proposed research programme

### Phase 1: Build a consonant tutorial framework

A coverage matrix will map the intended English consonant inventory by place and manner of articulation, voicing, observability, timing demands and likely tutorial requirements. The target English variety and phoneme inventory will be specified with a phonetics specialist. Existing lessons will be audited against the matrix, preserving artwork and instructional elements that remain suitable.

Development will expand through sound families, including voiced–voiceless pairs and consonants requiring less visible oral movements. Candidate additions include /v/, /z/, /ʒ/, /dʒ/, /t/, /d/, /k/, /ɡ/, /θ/, /ð/, /ŋ/, /l/, /r/, /w/, /j/ and /h/. Inclusion and sequence will depend on the target variety, expert review and learning context, rather than assuming that all these sounds can use the same tutorial or automated detector. The current initial-consonant scope must also expand where necessary: /ŋ/, for example, requires an appropriate non-initial context. Contexts and word materials will be documented per lesson.

Each lesson will have an explicit coverage status: tutorial drafted, expert-reviewed, usable in the app, feedback technically checked, learner-tested, or learning outcomes evaluated. Coverage will therefore mean more than the number of clickable sound icons. Where an action cannot be measured reliably, the tutorial will use demonstration and educator guidance without presenting an unvalidated detector as confirmation.

### Phase 2: Co-design and formative evaluation

DHH learners and educators will help identify which instructions, representations and interaction patterns are understandable and useful. Communication will be adapted to participants’ preferred languages and modalities. The existing English–Traditional Chinese interface will not be assumed suitable for Vietnamese or other participants; materials will be adapted and reviewed with the relevant community.

Participants will use tutorials from several sound families. Structured tasks will ask them to show or explain the next action, identify the purpose of a cue, choose a step to revisit, and attempt a revision. This operationalises the distinction between receiving feedback and acting on it (Hattie & Timperley, 2007; Cutumisu & Schwartz, 2021). Responses can be signed, spoken, selected or demonstrated. Observations will distinguish successful navigation from understanding and correct execution. Short interviews and accessible workload questions will explore confusion, divided attention and perceived control.


### Phase 3: Evaluate instructional support across consonant families

An instructional comparison will examine staged, interactive tutorials with planned fading against complete visual demonstrations followed by practice, drawing on segmentation and scaffolding as testable design principles (Mayer & Fiorella, 2021; van de Pol et al., 2010). Both conditions will use accessible materials, the same target sounds, equivalent practice opportunities, and matched post-attempt feedback. Star rewards and scoring rules will be held constant or removed from the comparison so that they do not confound the tutorial contrast.

The confirmatory design will be selected after formative work establishes recruitment feasibility, participant variability and task demands. A parallel-group design is preferable where learning a tutorial strategy could carry over between conditions. If recruitment supports only a smaller study, repeated baselines or a carefully planned multiple-baseline design across learners and sound sets will be considered, with correspondingly narrower causal claims. Sample size will be justified through a power or precision analysis rather than chosen from the number of available lessons.

Assessment will span multiple consonant families. Each learner will practise a manageable, balanced subset to avoid fatigue, while the study collectively evaluates broader coverage. Pretest, immediate posttest and a proposed delayed posttest two to four weeks later will include trials without live guidance. Untrained words containing practised consonants will assess generalisation; related but untrained consonants may provide an exploratory test of transfer.

The ambition is broad tutorial coverage. Evidence of effectiveness will be reported separately for each evaluated sound family, without implying that a sampled evaluation validates every lesson in the inventory.

## 6. Measures and analysis

To distinguish practice performance from retained learning (Maas et al., 2008), the primary learning outcome will be independent consonant production at delayed assessment, judged from recordings by trained raters blinded to condition and test point. A rubric developed with phonetics and DHH-education expertise will distinguish target-sound production from simple task completion. Rater agreement and disagreements will be reported. Acoustic measures will provide secondary evidence where appropriate; the app’s own stars will not serve as the ground truth for learning.

Process measures will include interpretation of instructions, appropriate choice of a revision, revisiting steps, requests for help, practice attempts and performance when prompts are withdrawn. Additional interaction logging will be developed explicitly for the study, since existing development logs do not capture all these constructs. A replay or retry alone will not be treated as proof that feedback was understood.

Where sample size permits, analyses will model condition, assessment point and consonant family while accounting for learner and item differences. Associations between feedback use and improvement will be examined as process evidence rather than automatically interpreted as causal mediation. Smaller samples will be reported through individual trajectories and uncertainty estimates. Qualitative analysis will explain where instructional cues fail and how these failures differ across consonant families.

## 7. Accessibility, ethics and feasibility

The study will support learner-chosen speech goals and complement existing communication and educational practices. Spoken-English production will not be presented as a replacement for sign language or as a requirement for successful communication. Participant age range, language background and recruitment arrangements will be agreed with the supervisor and community partners before the study is finalised.

Consent procedures will be accessible, with guardian consent and participant assent where required. Prior teaching relationships will be managed through independent recruitment or consent procedures. Existing connections described in the earlier proposal, including CED in Ho Chi Minh City, are potential routes for discussion, not confirmed study partnerships.

Research recordings and interaction logs will require a documented collection and retention plan. Camera images are not currently stored by the prototype; any proposed video recording for research would require separate explicit consent. Audio and derived measurements may still be identifying. Research data will remain outside the public code repository.

The project builds on an implemented platform, so the central development task is extending and evaluating tutorial design. A provisional two-year plan would allocate the first half-year to theory, expert review, ethics and the coverage matrix; the second to lesson expansion and formative evaluation; the third to the instructional study; and the final period to delayed assessment, analysis and writing. This schedule is subject to programme requirements and recruitment. The minimum defensible thesis outcome is a broad, documented tutorial framework with evaluated lessons across several consonant families, even if full-inventory implementation or a sufficiently powered learning trial cannot be completed.

## 8. Prospective supervision: use one version per application

### Version A — Maria Cutumisu

I am interested in studying how learners turn visual tutorial feedback into decisions about their next attempt. SeeSound provides an existing setting in which these decisions can be observed: learners can revisit a demonstration, repeat a step, request support, or attempt a sound with fewer prompts. Your research on feedback processing, feedback seeking and learning analytics offers a strong connection to this question (McGill University, n.d.-b). In particular, Cutumisu and Schwartz’s study of feedback choices and revision motivates examining learners’ actions around feedback, while its different task and age context means that the findings cannot simply be assumed to apply to DHH pronunciation learning. I would like to develop the measurement and experimental skills needed to distinguish access to feedback from understanding and productive use, and to investigate how these processes vary across consonant tutorials.

### Version B — Adam Dubé

I am interested in investigating which features make a visual pronunciation tutorial educationally useful. SeeSound already combines demonstrations, staged interaction and game-like progress cues, but these features need to be tested for their contribution to understanding and independent performance. Your research on educational technology, child–technology interaction and learning provides a strong methodological connection (McGill University, n.d.-a; Technology, Learning, & Cognition Lab, n.d.). I would like to examine how learners coordinate attention across a demonstration, their own movements and a live cue, and whether staged guidance helps them learn a sequence that they can later perform without the screen. Extending the tutorial library across consonant families would make it possible to study where an instructional design generalises and where it needs to change. The proposed connection concerns learning and interaction design; it does not assume that pronunciation or DHH education is an existing specialisation of the lab.

## Ghi chú thay đổi so với proposal cũ — dành cho Kiet

| Thành phần | Bản cũ gửi Peggy Mok | Bản mới theo hướng Learning Sciences |
|---|---|---|
| Câu hỏi trung tâm | Ứng dụng tại nhà thay được bao nhiêu lợi ích của ultrasound? | Tutorial trực quan giúp người học hiểu, thực hiện và tự làm được chuỗi cấu âm như thế nào? |
| Tham vọng | Hai tương phản, trọng tâm đối chiếu ultrasound | Mở rộng tutorial theo nhóm âm, hướng tới hệ phụ âm tiếng Anh |
| Nền tảng | Dự định xây ứng dụng sau khi đo ultrasound | SeeSound đã có tám âm và hai giao diện để tiếp tục phát triển |
| Đóng góp chính | Ánh xạ cấu âm–âm học và tỷ lệ bù lợi ích phòng lab | Kiến trúc tutorial có thể mở rộng; bằng chứng về hiểu hướng dẫn, sửa lần thử và học độc lập |
| Vai trò công nghệ | Ultrasound và acoustic mapping là điều kiện cốt lõi | Minh họa, hướng dẫn theo bước và tương tác là cốt lõi; cảm biến/chấm điểm hỗ trợ khi đủ tin cậy |
| Điều giữ lại | Readability, matched practice, independent outcome, delayed posttest | Giữ và phát triển thành đo hiểu hướng dẫn, đánh giá độc lập, giảm gợi ý, retention và transfer |
| Đối tượng DHH | Nhánh thăm dò có thể bỏ | Đối tượng thiết kế và đánh giá trung tâm; tuyển mẫu cần thỏa thuận và khả thi |
| Maria Cutumisu | Không phải người nhận bản cũ | Hiểu/sử dụng phản hồi, lựa chọn sửa, learning analytics |
| Adam Dubé | Không phải người nhận bản cũ | Thiết kế tương tác, chất lượng trải nghiệm học và hiệu quả instructional features |

**Phần đã có:** tám âm, minh họa và guide tùy bài, camera môi, một số live acoustic cues, thu/chấm và hai giao diện.

**Phần đề xuất mới do AI soạn để Kiet duyệt:** khung tutorial năm chức năng; mở rộng nhiều nhóm phụ âm; step-specific retry/adaptive support; fading có hệ thống; thí nghiệm so sánh; chỉ số hiểu/sử dụng phản hồi; retention và transfer. Không mô tả những phần này như tính năng đã hoàn thành.

**Cách gửi:** dùng chung phần 1–7; chọn đúng một đoạn ở phần 8 theo người nhận. Không cần đề nghị đồng hướng dẫn hoặc nói hai giáo sư đã đồng ý. Bản này chưa chốt giới hạn từ, biểu mẫu hay kỳ nhập học của McGill.

---

## References

Author–date citations are used throughout. Journal articles and chapters are listed alphabetically; official faculty/lab pages are included only to support supervisory alignment. DOI links identify the cited publications.

Cutumisu, M., & Schwartz, D. L. (2021). Feedback choices and their relations to learning are age-invariant starting in middle school: A secondary data analysis. *Computers & Education, 171*, 104215. https://doi.org/10.1016/j.compedu.2021.104215

Ertmer, D. J., & Goffman, L. (2011). Speech production accuracy and variability in young cochlear implant recipients: Comparisons with typically developing age-peers. *Journal of Speech, Language, and Hearing Research, 54*(1), 177–189. https://doi.org/10.1044/1092-4388(2010/09-0165)

Hattie, J., & Timperley, H. (2007). The power of feedback. *Review of Educational Research, 77*(1), 81–112. https://doi.org/10.3102/003465430298487

Hitchcock, E. R., Ochs, L. C., Swartz, M. T., Leece, M. C., Preston, J. L., & McAllister, T. (2023). Tutorial: Using visual–acoustic biofeedback for speech sound training. *American Journal of Speech-Language Pathology, 32*(1), 18–36. https://doi.org/10.1044/2022_AJSLP-22-00142

Maas, E., Robin, D. A., Austermann Hula, S. N., Freedman, S. E., Wulf, G., Ballard, K. J., & Schmidt, R. A. (2008). Principles of motor learning in treatment of motor speech disorders. *American Journal of Speech-Language Pathology, 17*(3), 277–298. https://doi.org/10.1044/1058-0360(2008/025)

Mayer, R. E., & Fiorella, L. (2021). Principles for managing essential processing in multimedia learning: Segmenting, pre-training, and modality principles. In R. E. Mayer & L. Fiorella (Eds.), *The Cambridge handbook of multimedia learning* (3rd ed., pp. 243–260). Cambridge University Press. https://doi.org/10.1017/9781108894333.025

McGill University. (n.d.-a). *Dr. Adam Dubé*. Retrieved November 3, 2026, from https://www.mcgill.ca/education/adam-dube

McGill University. (n.d.-b). *Dr. Maria Cutumisu*. Retrieved November 3, 2026, from https://www.mcgill.ca/education/maria-cutumisu

Meyer, M., Zosh, J. M., McLaren, C., Robb, M., McCaffery, H., Golinkoff, R. M., Hirsh-Pasek, K., & Radesky, J. (2021). How educational are “educational” apps for young children? App store content analysis using the Four Pillars of Learning framework. *Journal of Children and Media, 15*(4), 526–548. https://doi.org/10.1080/17482798.2021.1882516

Technology, Learning, & Cognition Lab. (n.d.). *TLC @ McGill University*. Retrieved November 3, 2026, from https://tlclab.owlstown.net/

van de Pol, J., Volman, M., & Beishuizen, J. (2010). Scaffolding in teacher–student interaction: A decade of research. *Educational Psychology Review, 22*, 271–296. https://doi.org/10.1007/s10648-010-9127-6

### Source-verification and scope note

Bibliographic details and the relevant abstract, publisher summary or accessible passage were checked against publisher pages, author/institutional copies or PubMed/PMC records. This revision does not claim a full critical reading of every cited work. Theoretical links to SeeSound are proposals for investigation, not findings about the app. Supervisory-fit sources were checked in the preceding drafting step. The prototype’s corpus numbers remain internal development results documented in app/METHOD_NOTES.md (§8c.al), not results from the external publications listed above. Reproduce those analyses and attach an identifiable research output before presenting them as established findings in a submission.

