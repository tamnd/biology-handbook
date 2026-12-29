---
title: Hệ gene và máy móc
source: content/F9-history-of-biology/13-genomes-and-machines/index.md
source_hash: "85415690"
translator: agent:f9-ch13
reviewed_by: ""
---

::: figure fig:f9-13-opening-plate {fig=f9-13-opening-plate width=1 alt="Hình vẽ một chiếc bàn dài chia ba phần. Bên trái, một tấm phim dựng trên hộp đèn, có bốn làn với những vạch ngắn đậm dưới các chữ A, C, G và T. Ở giữa là một cuốn sách mở với các hàng chữ in hoa, bên cạnh là một chồng bìa đục lỗ. Bên phải, một màn hình hiện một dải ruy băng gấp lại. Dưới ba phần là các năm 1977, 1965 và 2020."}
Ba cách cầm một trình tự trong tay. Đây là hình dựng lại, không theo tỉ lệ. Tấm phim cho thấy mười hai chữ đầu tiên của DNA phage phiX174, như bản ghi hiện nay của nó [@ena-j02482]. Cuốn sách cho thấy đoạn đầu của một protein trong cuốn *Atlas* năm 1965 [@dayhoff1965]. Dải ruy băng trên màn hình không phải một protein có thật.
:::

Năm 1965, một cuốn sách khoảng chín mươi trang ra đời ở Silver Spring, gần Washington. Hết trang này đến trang khác, sách ghi thứ tự các amino acid trong một protein, mỗi amino acid một chữ in hoa. Các tác giả, Margaret Dayhoff, Richard Eck, Marie Chang và Minnie Sochard, đã gom được 65 trình tự, và họ nhờ người đọc gửi về các lỗi và dữ liệu mới [@dayhoff1965].

Ngày 29 tháng 12 năm 2026, chúng tôi hỏi Protein Data Bank đang giữ bao nhiêu cấu trúc của phân tử lớn có được từ thí nghiệm. Câu trả lời là 265 176 [@rcsb2026]. Một ngân hàng thứ hai giữ các dự đoán của một chương trình máy tính cho hơn 214 triệu protein, theo lời những người làm ra nó năm 2024 [@varadi2024]. Máy đọc những thứ này, và phần lớn cũng do máy viết ra.

Trong khoảng sáu mươi năm, sinh học đã đi từ cái này đến cái kia bằng cách nào? Đây là phần lịch sử mới nhất trong tập sách, và nhiều người trong đó còn sống. Vì vậy mỗi con số đi kèm năm của nó, và vài câu hỏi vẫn để ngỏ. @fig:f9-13-opening-plate cho thấy ba vật nên nhớ: một tấm phim, một cuốn sách và một màn hình. Sinh học đã được lợi gì, ai đã làm công việc ấy, và ai đã được hỏi ý kiến?

## Mục tiêu

Sau chương này bạn có thể:

- đọc một trình tự DNA ngắn từ bốn làn của một tấm phim, và nói vì sao chiếc thang dừng ở mỗi chữ;
- kể điều gì thay đổi khi hàng trăm người cùng chia nhau một hệ gene, và Nguyên tắc Bermuda đòi hỏi gì ở họ;
- so sánh hai cách ghép một hệ gene, và dùng con số để kiểm tra điều mỗi nhóm khẳng định năm 2001;
- cân nhắc trường hợp người hiến RP11 với lập luận của cả hai phía;
- nói vì sao cần có một ngân hàng cấu trúc miễn phí trước khi một chương trình học được cách dự đoán chúng;
- giải thích một cuộc thử dự đoán mù cho thấy gì, và không lẫn dự đoán với thí nghiệm.

## Bạn đã sẵn sàng chưa?

Hãy trả lời năm câu hỏi này trước. Nếu một câu trả lời không đến, hãy đọc lại nơi được nêu sau câu hỏi.

::: check chk:f9-13-ready
1. Bao nhiêu chữ cái RNA gọi tên một amino acid, và người ta đọc được từ đầu tiên như vậy bằng cách nào? (Chương 8, Phân tử.)
2. Tấm ảnh của Franklin và Gosling cho biết gì, và vì sao nó chưa phải là một mô hình? (Chương 8, Phân tử.)
3. Tế bào HeLa đến từ đâu, và người ấy đã không được hỏi điều gì? (Chương 10, Những cơ thể bị sử dụng.)
4. Vì sao protein của hai con vật có tổ tiên chung gần nhau chỉ khác nhau ở ít chỗ? (Tập E1, Chương 3.)
5. Một mức giá cứ hai năm giảm một nửa. Sau mười năm còn lại bao nhiêu phần? (Tập F1, Chương 12.)
:::

## Bản đồ của chương

@fig:f9-13-chapter-map đặt các sự kiện chính lên một trục thời gian. Làn trên đi theo DNA, làn dưới đi theo protein. Hai làn gặp nhau khi cả hai bên đã có đủ dữ liệu để dạy một cỗ máy.

::: figure fig:f9-13-chapter-map {fig=f9-13-chapter-map width=1 alt="Một trục thời gian từ 1960 đến 2025, chia đều mười năm một. Làn trên, dành cho DNA, có chấm ở 1977 cho phage, 1996 cho Bermuda, 1997 cho người hiến ở Buffalo, 2001 cho hai bản nháp và 2022 cho một hệ gene trọn vẹn. Làn dưới, dành cho protein, có chấm ở 1965 cho cuốn Atlas, 1971 cho Protein Data Bank, 1994 cho cuộc thử mù đầu tiên và 2020 cho AlphaFold trong cuộc thử. Số nhỏ trong vòng tròn là mục của chương."}
Đường đi của chương theo thời gian. Số trong các vòng tròn là số của mục. Những bước bằng nhau trên trục là những khoảng năm bằng nhau.
:::

## Tiên đoán

Hãy viết câu trả lời cho hai câu hỏi này ra giấy trước khi đọc tiếp, và giữ tờ giấy lại.

1. Năm 2001, chạy máy để đọc một hệ gene người tốn khoảng 95 triệu đô la. Giả sử mức giá ấy cứ hai năm giảm một nửa, như giá của việc tính toán bằng máy trong một thời gian dài. Năm 2022 một hệ gene sẽ có giá bao nhiêu?
2. Một chương trình được luyện bằng mọi cấu trúc protein mà con người đã đo. Làm sao bạn biết được, một cách công bằng, nó có dự đoán nổi một cấu trúc mà nó chưa thấy hay không?

Bài thực hành trong @sec:a-genome-made-by-many-hands trả lời câu hỏi thứ nhất, và @sec:a-program-that-predicts-folds trả lời câu hỏi thứ hai.
