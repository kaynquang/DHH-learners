# Hướng dẫn chỉnh sửa bài báo (draft_1) cùng Kiet — trạng thái 2026-11-02

**Dành cho:** đồng tác giả / cộng tác viên sẽ cùng Kiet Pham sửa `draft_1` (bản PDF IEEE: "Visual Pronunciation Feedback for Deaf and Hard-of-Hearing Learners of English Consonants: A Feasibility Study of Recogniser-Assisted Scoring [TBD: working title]"; tác giả Kiet Pham, Quang Nguyen, Hui-Kai Su, National Formosa University).

**Vì sao cần file này:** draft viết **trước khi** có app cho trẻ. Từ đó hệ thống thay đổi nhiều (mục 2), nên nhiều câu trong bài không còn đúng, và có nhiều kết quả mới có thể đưa vào (mục 3). Mọi thay đổi và bằng chứng được ghi ở `app/METHOD_NOTES.md` — **các mục 8c.i → 8c.bb là phần quan trọng nhất**; file này chỉ chỉ đường tới đó, không thay thế nó. Bàn giao kỹ thuật chung: `HANDOFF_2026-11-02.md`.

> **Lưu ý đầu tiên:** file nguồn của bài (LaTeX/Overleaf) **không nằm trong repo**, chỉ có bản PDF Kiet đã gửi. Hãy hỏi Kiet file `.tex` và hình (Fig. 1–6) trước khi sửa.

---

## 0. Quy tắc làm việc với Kiet

1. **Tiếng Việt** khi trao đổi; bài báo bằng tiếng Anh.
2. **Không bịa.** Số liệu, trích dẫn, tên thiết bị, số người tham gia, mã đạo đức: nếu chưa có thì để `[TBD: ...]` màu đỏ như draft đang làm. Không "làm tròn cho đẹp".
3. **Mỗi con số trong bài phải truy được về một nguồn**: một mục METHOD_NOTES, một script trong `explore/pattern_lab/`, hoặc một bảng/hình đã có. Mục 3 ghi sẵn nguồn.
4. **Phân biệt ba mức bằng chứng** (rất quan trọng, vì bài nói về công cụ hỗ trợ trẻ khiếm thính):
   - **Đo trên dữ liệu công khai** (CMU ARCTIC, L2-ARCTIC): số liệu có thể báo cáo, nêu rõ giới hạn (giọng người lớn, nghe bình thường).
   - **Chỉnh theo nhật ký của một người lớn** (chính Kiet): chỉ là *thiết kế dựa trên quan sát*, không phải kết quả.
   - **Thử bằng micro giả / khuôn mặt giả / giọng tổng hợp**: chỉ chứng minh mã chạy đúng, **không** chứng minh có ích cho trẻ.
5. **Chưa có trẻ khiếm thính nào dùng công cụ.** Không viết "hiệu quả", "cải thiện phát âm", "trẻ hiểu được". Draft đã ghi đúng là "feasibility" (nhớ sửa chỗ còn lại, mục 4).
6. **Nội dung chữ trên giao diện do AI viết** (nhiều câu tiếng Anh và hầu hết tiếng Trung) chưa được chuyên gia duyệt. Nếu đưa ảnh chụp giao diện vào bài, phải nói rõ là bản thử nghiệm.
7. Dữ liệu riêng tư (`app/logs/`, `app/profiles/`) **không có trong git**; muốn tái tạo số liệu từ nhật ký phải xin file từ Kiet, và không đưa lên mạng.

---

## 1. Bài đang nói gì (tóm tắt để biết chỗ nào cần chạm)

- **Tóm tắt (Abstract):** công cụ web ghi một từ, tìm phụ âm đích, trả phán quyết 3 mức (correct / almost / not yet) + spectrogram + số đo + lời khuyên, theo UDL. Số đo kiểu Praat (CoG, VOT, mức hiss) cho **mức độ đúng**, recogniser đa ngôn ngữ cho **có phát đúng âm không**. Ngưỡng khớp Praat thủ công trong 2 Hz, nhưng loại nhầm **45 % /s/ và 43 % /ʃ/ đúng** trong tiếng L2 có chú thích; thêm recogniser giảm còn **8 % và 3 %**, vẫn phát hiện **100 % và 88 %** lỗi có chú thích.
- **I. Introduction:** 3 đóng góp: (1) công cụ web theo UDL, (2) ngưỡng từ giọng bản ngữ loại nhầm tiếng người học → thiết kế có recogniser, (3) quy trình đánh giá (leave-one-speaker-out, lỗi L2 có chú thích, kiểm soát ngữ cảnh).
- **II. Related Work:** biofeedback thị giác–âm học (Hitchcock 2023), nhận thức phụ âm ở người nghe kém, phát hiện lỗi phát âm L2, chọn từ. Có 2 đoạn `[TBD]` (độ tuổi tiếp thu của 8 từ; mở rộng CAPT/GOP/công cụ thương mại/UDL).
- **III. System and Method:** A. thiết kế tương tác (chọn từ, ghi hoặc upload, **dấu chấm kiểu Nhật**, trang hiệu chuẩn see/she/fee ×2); B. định vị phụ âm và số đo; C. chấm có recogniser; D. hiệu chuẩn theo người học (z-score trên 6 bản ghi, LDA).
- **IV. Data:** Bảng I (D1 sáu từ từ điển; ARCTIC 8 giọng; L2-ARCTIC 24 người, 6 ngôn ngữ mẹ đẻ, 3599 câu; D2/D3 **chưa thu**), tiền xử lý, quy trình đánh giá (có `[TBD]` lớn về Fig. 2).
- **V. Results:** Bảng II (8 âm), D1 khớp thủ công, **Bảng III** (nhận thức bản ngữ vs L2 cho /s/ /ʃ/), Bảng IV (/p/ /b/: VOT vs probe), rò rỉ ngữ cảnh (/f/–/θ/ không chấm được), /m/ /n/ /tʃ/ và cá nhân hoá.
- **VI. Limitations:** chưa có người DHH; câu cắt từ câu dài; ít lỗi có chú thích; ngưỡng tạm; recogniser cần cài; boundary detector có thể sai; chưa đo học tập.
- **VII. Pilot:** hai nhánh (giáo viên, người học) — gần như toàn `[TBD]`.
- **VIII. Conclusion, References [1]–[18].**

---

## 2. Điều gì đã thay đổi trong hệ thống kể từ draft (theo từng mục của bài)

> Cột "Nguồn" là mục trong `app/METHOD_NOTES.md`.

| Mục trong bài | Draft nói | Hiện tại | Nguồn |
|---|---|---|---|
| **Tổng quan hệ thống** | Một công cụ (ghi một từ → chấm) | **Hai giao diện** dùng chung gói chấm `app/fricative/`: **Dev/giáo viên** (cổng 8501: Practice, Teacher view, Calibrate, Log, Camera log, How it works) và **học sinh** (cổng 8502: Home, bản đồ 8 đảo, bài học, Sound Check, gương môi). Fig. 1 trong bài chụp từ app Dev. | 8b, HANDOFF §1 |
| **III.A** Phản hồi | Phán quyết **sau khi** ghi, dấu O/△/✕ kiểu Nhật | Ngoài phán quyết sau ghi còn có **phản hồi trực tiếp lúc nói**: chấm tròn xanh/vàng/đỏ (/s/ /ʃ/), thanh meter (/f/), cảnh **tàu hỏa** (/tʃ/), hướng dẫn **ngân rồi chuyển sang "smile"** (/m/ /n/), **con rắn** lớn dần (/s/ /ʃ/). Kết quả trẻ thấy là **sao 0–3**, màu và hình miệng, không còn dấu kiểu Nhật; **số liệu chỉ ở giao diện giáo viên**. | 8c.f, 8c.x–8c.z, 8c.af, 8c.an |
| **III.A** Camera | Không có | **Gương môi** bằng camera (MediaPipe Face Landmarker, chạy ngay trong trình duyệt): miệng "ma" (đường nét đứt) đi qua **3 bước** của bài + 3 ô sáng theo bước + thanh tiến độ; hình camera **không lưu, không gửi**. Có cho /m/ /n/ /p/ /b/ /s/ /ʃ/ /tʃ/ (không có cho /f/). | 8c.h, 8c.i–8c.j, 8c.ab–8c.ac, 8c.ao |
| **III.A** Hiệu chuẩn | Trang Calibrate: bé nói see/she/fee ×2 | **Với trẻ: bỏ.** Sound Check chỉ đo phòng (3 s im lặng) + nguyên âm "aaa" kéo dài **2 lần**; hệ số cỡ giọng = F3 trung vị / 2625 Hz, giới hạn 0,85–1,5, dịch ranh giới /s/–/ʃ/ và độ rộng vùng vàng. Calibrate cũ chỉ còn ở app Dev (công cụ nghiên cứu). | 8c.d |
| **III.D** | z-score trên 6 bản ghi see/she/fee, LDA trên 8 giọng bản ngữ | Lý do bỏ: với trẻ khiếm thính, **chính /s/ /ʃ/ /f/ là âm đang học**; lấy chúng làm chuẩn thì "chuẩn" là cái sai của bé, điểm chỉ đo "có giống lần calibrate không". Profile thử "test 1" cho thấy cả đoạn "tiếng xì" bị đo nhầm vào nền ồn (CoG 275–794 Hz cho "see"). Đo F3 thử trên nguyên âm tổng hợp nam/nữ/trẻ: lệch **dưới 6 %**; trần formant phải theo cao độ (5000/5500/7000 Hz). **Chưa thử giọng thật, chưa thử trẻ.** | 8c.d |
| **III.B** Đo /s/ /ʃ/ | CoG trên 50 % giữa, cửa sổ chữ nhật, luỹ thừa phổ 2 (Praat) | Phép chấm sau ghi **giữ nguyên**. **Chấm tròn trực tiếp dùng phép đo khác**: CoG **trọng số công suất, 2–8 kHz**, vùng /ʃ/ < 3940 Hz, /s/ > 4540 Hz (ranh 4240 ± 300) nhân hệ số cỡ giọng; chọn từ 4 cách trên 7104 mẫu ARCTIC. | 8c.al |
| **III.B** /tʃ/ | "rise time và độ dốc của đường bao" | Rõ hơn: **độ dốc lớn nhất của đường bao 5 ms (dB/ms)** dải 2,5–7,9 kHz và **độ dài tiếng xì**; xanh nếu dốc ≥ 10 dB/ms (vàng ≥ 5) và xì ≥ 85 ms (vàng ≥ 70). Rise time 10–90 % bị bỏ (AUC 0,45–0,47). | 8c.v, 8c.w |
| **III.C** Recogniser | wav2vec2 XLSR-53 + probe | **Không đổi** cho phán quyết sau ghi (GOP cho /p b m n tʃ khi có model). Mới: **không dùng** recogniser/crop để chấm tiếng xì kéo dài (xem hàng dưới). | 8, 8c.ak |
| **Kết quả cho /s/ /ʃ/ khi bé kéo dài tiếng** | (không đề cập) | Bé kéo dài "shhh" rồi chuyển "ee" thì pipeline từ chối ("No consonant was heard at the start") vì đuôi bản ghi đổi; còn nói nhanh "she" thì qua → **mâu thuẫn mục đích**. Thử cắt bản ghi theo tiếng xì đầu rồi chấm: **bỏ** (đầu cắt lệch 0,05–0,4 s, không tái hiện được lỗi vì app trẻ không lưu âm). Thay bằng: **kết quả lấy từ cái guide trực tiếp thấy**: ≥ 0,8 s trong vùng = xanh, ≥ 0,4 s = vàng, < 0,3 s = "quá ngắn". | 8c.ak |
| **IV** Chất lượng thu | không có | **Cổng chất lượng** (`fricative/noise.py`): quá ồn / quá nhỏ / quá to → **không chấm**. Ngưỡng SNR đặt 20 dB gây chặn nhầm (SNR thực 16–24 dB trong phòng thường); hạ còn **12 dB**. Mức "quá nhỏ" −45 dBFS tự đặt, chưa kiểm. | 8c.b, 8c.q |
| **Luật sao** | không có | Xanh = 3 sao; vàng gần xanh = 2; vàng gần đỏ = 1 (điểm chia 0,65); đỏ = 0. Giữ kết quả tốt nhất mỗi từ; "done" ở 3 sao. **Mới (2026-11-02): các âm mở lần lượt**, âm sau chỉ mở khi âm trước có ≥ 1 sao. **Tất cả là lựa chọn thiết kế, chưa kiểm chứng.** | 8c.c, 8c.ba |
| **Ngôn ngữ giao diện** | Anh (+ vài chỗ Trung/pinyin) | Anh **+ Trung phồn thể** mọi nơi; "say ee" đổi thành "**smile**" ở mọi chỗ trẻ đọc. Chữ Trung do AI viết, **chưa duyệt**. | 8c.ap, 8c.aq |
| **Giao diện** | Streamlit mặc định | Theo mockup của người dùng + ảnh của một bot vẽ ảnh: trang Home SeeSound (đường đi 8 âm, nhân vật xanh), bản đồ, giao diện "bầu trời" mọi trang, tên + mặt bé trai/gái + sao của từng bé. | 8c.ar–8c.ba |
| **Dữ liệu thử nghiệm** | không có | **Nhật ký số khi thử** (`app/logs/camera.jsonl`, chỉ số: không hình, không tiếng) do người dùng cho phép, để đối chiếu camera và micro; xem ở trang Dev "Camera log". | 8c.m |

**Hai điều không được viết sai:**
- **/p/ và /b/ chỉ có phản hồi trực tiếp bằng camera (miệng), không có phản hồi trực tiếp bằng âm thanh** (hơi bật của /p/, giọng của /b/): bé làm đúng 3 hình miệng trong im lặng vẫn thấy 3 ô sáng; sao vẫn chỉ lấy từ kết quả sau ghi. Quyết định của người dùng: để nguyên. Ghi vào Limitations. (8c.ao, 8c.bb)
- Các nguyên âm hướng dẫn ("smile") dựa vào **độ rộng môi so với môi của chính bé** và có tiếng; **không** đo lưỡi, và camera không thấy lưỡi.

---

## 3. Kết quả mới có thể đưa vào bài (kèm nguồn và giới hạn)

### 3.1 Đo trên dữ liệu công khai (có thể báo cáo, ghi giới hạn)
1. **Chấm tròn trực tiếp so với phép chấm chính** (7104 token ARCTIC, 4 giọng: bdl, rms nam; slt, clb nữ; nhãn festvox, 16 kHz; giữa 60 % token; mô phỏng analyser của trình duyệt: cửa sổ Blackman 2048, làm mượt 0,5, khung 16,7 ms): **AUC /s/ vs /ʃ/**: phép chấm chính (Praat, công suất, cả phổ) **0,92** (độ chính xác cân bằng 0,86 tại 4790 Hz); cách dùng ban đầu cho chấm tròn (biên độ, 1–8 kHz) **0,76** (0,72 tại 4360 Hz); cách chọn (công suất 2–8 kHz) **0,86** (0,79 tại 4240 Hz). Trung vị /s/ 4828–6258 Hz, /ʃ/ 3956–4425 Hz theo giọng; điểm giữa khác nhau theo giọng (bdl 3944, rms 4028, slt 4467, clb 4748 Hz). → **Phản hồi trực tiếp kém hơn phép chấm sau ghi; hai chiều nhầm khoảng 1 lần trong 4.** Script: `explore/pattern_lab/arctic_dot_cog.py`, `dot_cog_variants.py`, `dot_cog_zones.py`, `dot_cog_margins.py`. Nguồn: 8c.al.
2. **/tʃ/ so với /ʃ/ và /t/** (ARCTIC bdl nam, slt nữ; 1132 câu mỗi giọng; /tʃ/ 218 + /ʃ/ 325 + /t/ ≈ 2200 token mỗi giọng; dải 2,5–7,9 kHz): **độ dốc lớn nhất** tách /tʃ/ khỏi /ʃ/ với **AUC 0,83 (bdl) và 0,87 (slt)**, độ chính xác cân bằng 0,82 và 0,81; ranh tốt nhất **khác theo giọng** (11,8 và 3,8 dB/ms); trung vị độ dốc: /tʃ/ 24,6 và 8,6, /ʃ/ 4,3 và 2,7 dB/ms. Độ dài tiếng xì: AUC 0,65–0,68 với /ʃ/ nhưng **0,89–0,91 với /t/** (ranh 56 và 71 ms; /tʃ/ 95–110 ms, /t/ 34–39 ms). Rise time 10–90 %: 0,45–0,47 (vô dụng, khớp tài liệu: độ dốc, không phải độ dài đường lên, mang tín hiệu). CoG **không** tách /tʃ/ khỏi /ʃ/ (4,1 vs 4,1 và 4,3 vs 4,4 kHz). Script: `arctic_ch.py`, `arctic_ch_roc.py`. Nguồn: 8c.v. **Giới hạn:** tiếng nói người lớn, 2 giọng, cạnh đoạn 10 ms.
3. **Từ đứng sau một khoảng nghỉ thật** (ARCTIC slt, không có /tʃ/): /ʃ/ dốc 2,5 dB/ms (IQR 2,0–2,8, n = 24); /t/ 28 (n = 14), xì /t/ 64,5 ms. Cắt token ARCTIC rồi đệm im lặng **không dùng được** (AUC 0,56): cắt làm mọi khởi đầu thành đột ngột. Script: `arctic_isolated.py`. Nguồn: 8c.w.
4. **Giọng mô phỏng** F3 (hệ số cỡ giọng): lệch < 6 % trên nguyên âm tổng hợp; chưa thử giọng thật. Nguồn: 8c.d. Test: `app/tests/test_vtl.py`.

### 3.2 Quan sát từ nhật ký của **một người lớn** (chỉ dùng để giải thích thiết kế, không báo như kết quả)
5. **Môi khi nói "ee" (smile)**: tại các khung có giọng nhưng không có tiếng xì (n = 228 khung, các lượt "cheat" và "she"), độ rộng môi so với môi thả lỏng cùng lượt ở các phân vị 10/25/50/75/90 = **0,95 / 1,01 / 1,11 / 1,18 / 1,40**; khoảng hở môi trong/chiều cao mặt = 0,056 / 0,062 / 0,071 / 0,087 / 0,126. Tỉ lệ khung đạt ngưỡng ×1,08 / ×1,05 / ×1,03 / ×1,00 = 64 / 69 / 75 / 79 %. Ngưỡng hiện tại **×1,03**. → **Nụ cười của "ee" nhỏ; ngưỡng cười phải thấp thì mới nhận.** Nguồn: 8c.ag.
6. **Độ trễ từ hết tiếng xì đến khi có giọng** (13 lượt có trễ > 300 ms, "cheat" và "she"): 586–2910 ms, 11/13 dưới 1,5 s. Cho phép hiện **2,0 s** (hạng mục trong code là `TRAIN_BRIDGE_S`). Một phần trễ là do chờ mở môi (cổng môi). Ở bài dùng "VOT" cho độ trễ này sẽ **gây nhầm với VOT của phụ âm nổ** → dùng "voice-onset delay after the hiss". Nguồn: 8c.ah, 8c.aj. Tìm kiếm tài liệu: không có nghiên cứu đo khoảng này ở trẻ khiếm thính (8c.y, chỉ đọc trích đoạn).
7. **Bản ghi thật của "she"**: CoG chấm điểm **5,4–6,9 kHz** (mô hình nhận dạng nghe "sh", kết quả vàng) trong khi chấm tròn cũ cho **3,1–4,2 kHz**; /ʃ/ của giọng này nằm ở nơi /s/ người lớn nằm (ARCTIC 5,3–6,3 kHz). → vùng cố định không hợp mọi giọng; **chưa quyết** có học vùng từ chính âm của bé hay không (đừng khẳng định hướng nào). Nguồn: 8c.ah, 8c.ai.
8. **/f/ bị từ chối** (4 lần thu "fee"): ba lỗi độc lập: ù do hơi thổi vào micro (CoG 384–557 Hz, cắt dưới 150 Hz thì thành 3,5–5 kHz); model im lặng trên bản thu mà luật số đo cho vàng. Hai sửa nhỏ (cổng "có tiếng xì không" dùng bản cắt thấp; /f/ tối đa vàng khi model không xác nhận). Nguồn: 8c.g.
9. **Độ trễ của thanh "smile"** đo bằng micro giả + khuôn mặt giả: thanh nhúc nhích ngay mẫu đầu sau khi có giọng, đầy sau **≈ 0,48 s** (= 0,5 s giữ giọng yêu cầu); **không phải đo với người thật**. Nguồn: 8c.am.

> **Quan trọng:** các số 5–8 tính **tạm bằng script ad hoc trong phiên làm việc, không lưu thành script**; muốn đưa vào bài phải **viết lại script** chạy trên `app/logs/camera.jsonl` và `quality.csv` (xin file từ Kiet) và lưu vào `explore/`.

### 3.3 Tài liệu đã tìm (chỉ đọc trích đoạn — **phải đọc bản đầy đủ trước khi trích dẫn**)
- Castleman & Diehl (ASA 1996): độ dài xì và khoảng nghỉ phân biệt /ʃ/–/tʃ/ tốt hơn rise time; nghe kém làm người nghe chuyển sang dựa vào độ dài xì.
- PMC5831615: trẻ có/không có cấy ốc tai đo độ dài xì, rise time, CoG cho /tʃ/ /ʃ/ /s/; trẻ Ba Tư cấy ốc tai không tách được /ʃ/ và /tʃ/; với người cấy ốc tai nói tiếng Anh, lỗi /s/ thường là [ʃ], /tʃ/ chưa đầy đủ ngay cả 6 năm sau cấy.
- Stark 1972 (hiển thị phổ cho /ba/ /pa/), SIM (Speech Illumina Mentor, 6/7 trẻ điếc nặng cải thiện độ rõ nguyên âm ≥ 13 %, mẫu nhỏ hội nghị), trò chơi âm xì tiếng Bồ Đào Nha, bài engine game nguyên âm (UTS): trẻ bực vì độ trễ nhỏ → hình phải theo âm ngay.
- Horga, Mildner, Sindija 2002: trẻ nghe kém Croatia nói chậm hơn khoảng 21 % (nhẹ) – 43 % (điếc) và biến thiên độ dài lớn hơn.
- Nguồn chuyên gia trị liệu (không phải nghiên cứu có đối chứng) về hình "tàu hỏa choo-choo" cho /tʃ/.
Chi tiết ở 8c.t, 8c.u, 8c.y.

---

## 4. Việc cần sửa trong bài, theo thứ tự ưu tiên

### 4.1 Cấu trúc và nội dung
1. **Tiêu đề / đóng góp**: mở rộng từ "recogniser-assisted scoring" sang **"live visual guidance + recogniser-assisted scoring"** (nếu Kiet đồng ý); thêm đóng góp thứ 4: *phản hồi trực tiếp bằng hình, hiệu chuẩn không cần bé nói đúng âm đích, và các thiết kế rút ra từ nhật ký*.
2. **Thêm mục "Live visual guidance"** (trong III): các hiển thị theo âm (chấm tròn, meter, tàu hỏa, hum rồi smile, rắn, gương môi + miệng ma), nguyên tắc ("hình phải theo âm ngay", "một cái nhìn đơn giản", "không bắt bé nói đúng để hiệu chuẩn"), các bước đo phòng (0,6 s, phân vị 25, chỉ được giảm), và số đo mục 3.1.
3. **Viết lại III.D** theo nguyên tắc mới (hiệu chuẩn bằng "aaa" + đo phòng, không dùng âm đích). Giữ đoạn cũ như *công cụ nghiên cứu ở app Dev* nếu cần.
4. **Viết lại III.A + Fig. 1**: Fig. 1 hiện chụp app Dev. Làm hai khung: giao diện giáo viên (như Fig. 1) và giao diện trẻ (Home → bài học → gương môi). Ảnh chụp giao diện trẻ làm sau khi người dùng chốt ảnh nền (hiện có ảnh 1024 px).
5. **Cập nhật Table II/III/IV**: không đổi số (số cho phép chấm sau ghi không thay đổi). **Không đưa** số mục 3.2 vào Table II.
6. **Thêm vào V** một bảng/hình nhỏ: AUC của ba cách đo chấm tròn (mục 3.1.1) và mục /tʃ/ (3.1.2). Có thể làm Fig. 5-like bằng `explore/pattern_lab/`.
7. **Đạo đức (VII.C)**: thêm đoạn về **camera**: ảnh xử lý ngay trong trình duyệt, **không lưu, không gửi**, trẻ chỉ thấy hình miệng hoạt hình, cần **đồng ý của phụ huynh/nhà trường**; nhật ký chỉ số trong giai đoạn thử, không có hình hay giọng. Thêm mã phê duyệt `[TBD]`.
8. **VII (Pilot)**: thêm nhánh **"technical pilot"** (trước khi có trẻ): độ trễ hiển thị, độ lặp lại của chấm tròn trên cùng một người, so với chấm của hai giáo viên mù. Giữ hai nhánh cũ.
9. **VI (Limitations)**: thêm: (a) **không có người DHH**, nhật ký chỉ của một người lớn; (b) ngưỡng của gương môi, độ dốc /tʃ/, thời gian giữ… **đoán theo một người**; (c) chấm tròn yếu hơn chấm chính (0,86 vs 0,92) và hệ số cỡ giọng chưa kiểm trên giọng ARCTIC; (d) **/p/ và /b/ không có phản hồi âm thanh trực tiếp**; (e) camera không thấy lưỡi, nhận "rounded lips" chưa đáng tin; (f) kết quả giao diện chỉ kiểm bằng micro/khuôn mặt giả; (g) chữ Anh/Trung trên giao diện chưa duyệt; (h) luật sao và khoá theo thứ tự là lựa chọn thiết kế.
10. **VIII (Conclusion)**: thêm một câu về phản hồi trực tiếp (và nói rõ "chưa đo học tập").

### 4.2 Lỗi và chỗ chưa nhất quán đã thấy trong draft
- Abstract trích "**(Li et al., 2017)**" nhưng danh mục không có Li: có vẻ nhầm với **[16] Yang et al. 2017** (fricative Mandarin ở trẻ cấy ốc tai). Kiểm lại.
- VII.A viết sai ký hiệu `//ʃ//` và `/t/ʃ//` (lặp dấu gạch).
- VII.B có "Section **??**" (nhãn tham chiếu hỏng) — `[TBD: fix label]`.
- IV.C có `[TBD]` lớn về Fig. 2: chưa có confusion matrix; ghi "leave-one-speaker-out" cho tiếng L2 nhưng hiện mới tách nhóm phát triển/kiểm tra; bước 4 phải viết "**feasibility**", không phải "effectiveness".
- III.A "**dấu kiểu Nhật**" (không còn đúng với giao diện trẻ; sao và màu).
- Bảng I ghi D1 "6 dictionary words (see, she, fee; UK, US)": cần chắc rằng giải thích đúng; các `[TBD]` ở II (chọn từ, mở rộng CAPT/GOP/UDL), IV.A (D2/D3), VII, Acknowledgment còn mở.
- Fig. 1 và Fig. 2 mô tả quy trình **cũ**; tên bảng "Table II" có chú thích *a–e* đã dài, nên kiểm lại khi thêm hàng.

---

## 5. Câu hỏi còn chờ Kiet quyết (đừng tự quyết thay)
1. Có đổi tiêu đề/đóng góp theo hướng "live visual guidance" không?
2. Giữ hay bỏ câu về tuổi tiếp thu 8 từ (cần tra Kuperman et al. 2012)?
3. **File LaTeX và hình gốc** ở đâu?
4. Đạo đức: số phê duyệt, cơ sở thu, đối tượng (người nghe EFL trước, DHH sau) — hiện chưa có.
5. Có thu D2/D3 (từ đơn) không, và khi nào; có thể dùng **nhật ký camera/mic** làm một nguồn dữ liệu mới (D4) nếu có đồng ý.
6. Có đưa app vào bài với tên **SeeSound** không?
7. Hướng cho /tʃ/ ("cheat" có thể cần từ khác) và chữ tiếng Trung (ai duyệt).

---

## 6. Cách làm việc đề xuất (để không bỏ sót)
1. Hỏi Kiet file `.tex`, hình, và `app/logs/` nếu cần tái tạo số.
2. Đọc `HANDOFF_2026-11-02.md` (mục 0–3) rồi `app/METHOD_NOTES.md` các mục **8c.d, 8c.f, 8c.h, 8c.q, 8c.v–8c.al, 8c.ao, 8c.bb**.
3. Làm theo thứ tự 4.1 (1 → 10), mỗi mục một lần sửa, đánh dấu đoạn mới bằng màu để Kiet dễ thấy; số mới ghi nguồn bằng chú thích ngay trên file `.tex`.
4. Viết lại script cho các số ad hoc ở 3.2 (nếu dùng) và lưu vào `explore/pattern_lab/`; ghi vào METHOD_NOTES (`8c.bc…`).
5. Kiểm lại **mọi con số trong Abstract và Table II–IV** bằng cách chạy lại script gốc trong `explore/pattern_lab/` (README ở đó); con số trong draft **chưa được AI viết app kiểm lại**, chỉ thừa hưởng từ bản draft.
6. Khi Kiet chốt nội dung: cập nhật các mục `[TBD]`, xoá màu đỏ, kiểm chính tả ký hiệu IPA, kiểm tài liệu trích.
