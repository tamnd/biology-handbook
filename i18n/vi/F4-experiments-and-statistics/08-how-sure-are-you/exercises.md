---
title: Bài tập
source: content/F4-experiments-and-statistics/08-how-sure-are-you/exercises.md
source_hash: 25c7c014
translator: agent:f4-ch08
reviewed_by: ""
---

Một sao nghĩa là một bài ngắn, và ba sao nghĩa là một dự án nhỏ. Với mỗi bài, hãy hỏi: đây là câu hỏi về độ tản của dữ liệu hay độ tản của trung bình, và cỡ mẫu có đổi câu trả lời không?

::: exercise exr:f4-08-spread-or-mean {level=1 kind=context}
Với mỗi câu hỏi, hãy nói độ lệch chuẩn hay sai số chuẩn trả lời nó.

1. Các con bọ cánh cứng riêng lẻ biến thiên về chiều dài bao nhiêu?
2. Trung bình mẫu của tôi có khả năng nằm cách trung bình thật bao xa?
3. Đo thêm bọ cánh cứng có làm con số này nhỏ lại không?
:::

::: exercise exr:f4-08-compute-se {level=1 kind=computation}
Một mẫu 64 hạt có khối lượng trung bình \qty{25}{mg} và độ lệch chuẩn \qty{8}{mg}.

1. Hãy tính sai số chuẩn của trung bình.
2. Một mẫu lớn bao nhiêu sẽ giảm một nửa sai số chuẩn?
3. Hãy cho khoảng tin cậy 95 phần trăm cho trung bình, dùng hệ số nhân 2,0.
:::

::: exercise exr:f4-08-root-n {level=1 kind=computation}
Một nghiên cứu có sai số chuẩn \qty{4}{g} từ một mẫu 25.

1. Độ lệch chuẩn của dữ liệu là bao nhiêu?
2. Sai số chuẩn sẽ là bao nhiêu từ một mẫu 100 của cùng dữ liệu đó?
3. Mẫu phải lớn lên theo hệ số nào để cắt sai số chuẩn từ \qty{4}{g} xuống \qty{1}{g}?
:::

::: exercise exr:f4-08-read-interval {level=2 kind=context}
Một bài báo báo cáo một diện tích lá trung bình \qty{30}{cm^2}, khoảng tin cậy 95 phần trăm \qty{28}{cm^2} đến \qty{32}{cm^2}.

1. Hãy nêu, bằng lời đúng, khoảng khẳng định gì.
2. Một người đọc nói có 95 phần trăm khả năng trung bình thật nằm giữa \qty{28}{cm^2} và \qty{32}{cm^2}. Hãy giải thích cái sai.
3. Một người đọc khác nói một nghiên cứu lặp lại chắc 95 phần trăm sẽ cho một trung bình giữa \qty{28}{cm^2} và \qty{32}{cm^2}. Hãy giải thích cái sai của câu này nữa.
:::

::: exercise exr:f4-08-widen-narrow {level=2 kind=context}
Một khoảng tin cậy 95 phần trăm cho một trung bình ra rộng hơn bạn mong.

1. Hãy nêu ba thứ mà mỗi thứ làm khoảng rộng hơn, và với mỗi thứ nói nó tác động qua phần nào của công thức.
2. Trong ba cái, cái nào bạn đổi được sau khi dữ liệu đã vào, và cái nào chỉ đổi được trước?
3. Một đồng nghiệp gợi ý báo cáo một khoảng 90 phần trăm thay vào để làm nó hẹp hơn. Điều này có trung thực không? Hãy nói vì sao có hoặc không.
:::

::: exercise exr:f4-08-name-the-bar {level=2 kind=data}
Một hình cho thấy hai nhóm, đối chứng và được xử lý, mỗi nhóm một chấm với một thanh, và chú thích chỉ nói trung bình cộng trừ sai số.

1. Hãy liệt kê ba thứ thanh có thể là.
2. Với nhóm được xử lý, chấm ở \qty{50}{} và thanh vươn tới \qty{54}{}. Hãy cho bề dài của thanh, và nói vì sao một con số đó không đủ để phán xét kết quả chắc đến đâu.
3. Hãy viết lại chú thích để một người đọc đọc được hình, tự nghĩ ra một sự thật còn thiếu.
:::

::: exercise exr:f4-08-pseudo-se {level=2 kind=context}
Một nhóm đo cùng một hoóc môn trong máu của 3 con chuột, lấy 100 lần đọc từ mỗi con, và báo cáo một sai số chuẩn tính từ cả 300 lần đọc.

1. Số đơn vị độc lập ở đây là bao nhiêu, và nhóm đã dùng cái gì thay vào?
2. Hãy giải thích vì sao sai số chuẩn của họ nhỏ hơn thực tế rất nhiều.
3. Hãy mô tả cách họ đáng lẽ phải tính sai số chuẩn của mức hoóc môn trung bình qua các con chuột.
:::

::: exercise exr:f4-08-two-studies {level=3 kind=data}
Hai nghiên cứu đo hàm lượng nitơ trung bình của lá trên một ngọn đồi. Nghiên cứu A đo 16 lá và báo cáo một trung bình 2,0 phần trăm với độ lệch chuẩn 0,8 phần trăm. Nghiên cứu B đo 400 lá và báo cáo một trung bình 2,1 phần trăm với độ lệch chuẩn 0,8 phần trăm.

1. Hãy tính sai số chuẩn và khoảng tin cậy 95 phần trăm cho mỗi nghiên cứu, dùng hệ số nhân 2,0.
2. Hai trung bình khác nhau 0,1 phần trăm. Dùng các khoảng, hãy nói hai nghiên cứu có bất đồng về trung bình thật không.
3. Một người đọc nói Nghiên cứu B thấy lá biến thiên nhiều hơn vì nó có thanh độ lệch chuẩn dài hơn. Điều đó đúng không? Hãy giải thích các độ lệch chuẩn bằng nhau và các sai số chuẩn không bằng nhau mỗi cái nói gì.
:::

::: exercise exr:f4-08-design-interval {level=3 kind=context}
Bạn định đo chiều cao trung bình của một loài cỏ trong một cánh đồng và muốn khoảng tin cậy 95 phần trăm vươn không quá \qty{1}{cm} mỗi bên trung bình. Một thử nghiệm mồi 10 cây cho một độ lệch chuẩn \qty{5}{cm}.

1. Dùng hệ số nhân 2,0, hãy tính sai số chuẩn bạn cần, rồi cỡ mẫu cho ra nó.
2. Hãy nói bạn đã phải giả định gì về độ lệch chuẩn mồi, và một độ tản thật lớn hơn sẽ đổi câu trả lời của bạn thế nào.
3. Hãy mô tả một giới hạn thực tế có thể ngăn bạn đạt cỡ mẫu, và bạn sẽ báo cáo gì nếu không đạt được.
:::
