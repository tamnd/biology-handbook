---
title: Giữa và trong
source: content/F4-experiments-and-statistics/13-many-groups/02-between-and-within.md
source_hash: f19ef9b0
translator: agent:f4-ch13
reviewed_by: ""
---

Để thử tất cả các nhóm cùng lúc, hãy bắt đầu từ một hình dung xem dữ liệu sẽ trông thế nào nếu phân bón chẳng làm gì. Các cây trong một nhóm không giống hệt nhau: chúng khác nhau về hạt, về đất, về góc bàn chúng đứng. Độ trải trong nhóm đó có mặt dù phân bón có tác động hay không. Vì nó, trung bình của một nhóm vài cây không phải một con số cố định; nó lắc khỏi giá trị nhóm thật một lượng đặt bởi độ trải trong nhóm. Vậy ngay cả bốn nhóm cùng nhận một loại phân cũng cho thấy bốn trung bình hơi cách nhau. Câu hỏi của chương là liệu các trung bình có cách xa nhau hơn cái lắc đó giải thích nổi hay không.

Điều đó biến một câu hỏi thành một so sánh của hai độ trải. Cái thứ nhất là độ trải trong các nhóm: các cây của một nhóm tản quanh trung bình nhóm của chính chúng xa đến đâu. Cái thứ hai là độ trải giữa các nhóm: các trung bình nhóm tản quanh trung bình chung, trung bình của tất cả các cây gộp lại, xa đến đâu. Phương pháp đo cả hai và đặt cái này chọi cái kia là chủ đề của phần còn lại của chương.

::: definition def:f4-13-anova (Phân tích phương sai)
Phép thử đo hai độ trải này và cân cái này với cái kia là **phân tích phương sai**. Nó hỏi liệu ba trung bình nhóm trở lên có khác nhau nhiều hơn mức độ biến thiên trong nhóm giải thích nổi hay không. Nó tách tổng độ trải của dữ liệu gộp thành một phần giữa nhóm, độ tản của các trung bình nhóm quanh trung bình chung, và một phần trong nhóm, độ tản của các số đo quanh trung bình nhóm của chính chúng, rồi so sánh hai cái. Tên ngắn là ANOVA.
:::

Mỗi phần được đo như một phương sai, theo cách của Chương 7: một tổng bình phương độ lệch chia cho bậc tự do của nó. Với phần trong nhóm, bạn lấy độ lệch của mỗi số đo so với trung bình nhóm của chính nó, bình phương lên, và cộng các bình phương qua mọi nhóm. Với phần giữa nhóm, bạn lấy độ lệch của mỗi trung bình nhóm so với trung bình chung, bình phương lên, cân nó theo cỡ nhóm, và cộng qua các nhóm. Chia mỗi tổng bình phương cho bậc tự do của chính nó cho ra hai ước lượng phương sai, gọi là trung bình bình phương. Bậc tự do được đếm trong @sec:degrees-of-freedom; ở đây điểm cốt là chính sự tách.

Đây là ví dụ xuyên suốt của chương. Bốn nhóm, mỗi nhóm năm cây con: một đối chứng và ba loại phân, A, B và C. Chiều cao chồi tính bằng xentimét sau hai tuần ở dưới, đã xếp thứ tự trong mỗi nhóm.

::: example ex:f4-13-the-data (Bốn nhóm và các trung bình của chúng)
Đối chứng: 11, 12, 13, 14, 15, với trung bình $\bar{x} = 13$. Phân A: 15, 16, 17, 18, 19, với trung bình $17$. Phân B: 13, 14, 15, 16, 17, với trung bình $15$. Phân C: 19, 20, 21, 22, 23, với trung bình $21$. Gộp cả hai mươi cây cho ra trung bình chung $(13 + 17 + 15 + 21) / 4 = 16.5$ xentimét, vì các nhóm bằng cỡ nhau. Bốn trung bình nhóm chạy từ 13 đến 21, một độ trải 8 xentimét. Trong mỗi nhóm năm cây chạy qua 4 xentimét. Độ trải giữa nhóm trông rộng bên cạnh độ trải trong nhóm, đó là gợi ý nhìn thấy được rằng các loại phân đã làm gì đó.
:::

@fig:f4-13-between-within đặt hai độ trải cạnh nhau. Bên trái phân bón chẳng làm gì: bốn trung bình nhóm ngồi sát nhau, trong bề rộng của độ tản trong nhóm, và độ trải giữa nhóm không lớn hơn độ trải trong nhóm. Bên phải phân bón tác động: các trung bình nhóm bị kéo ra xa, nên độ trải giữa nhóm đứng cao hẳn trên độ trải trong nhóm, cái vẫn không đổi. Mắt đọc ra khác biệt ngay. Phần tiếp theo biến cách đọc đó thành một con số duy nhất.

::: figure fig:f4-13-between-within {fig=f4-13-between-within width=1 alt="Hai khung, mỗi khung có bốn cột điểm trên một thang chiều cao tính bằng xentimét và một đoạn ngang ở trung bình của mỗi nhóm. Khung trái, ghi không tác động, có bốn trung bình nhóm nằm sát nhau gần mười lăm, không cách nhau xa hơn độ trải của các điểm bên trong một nhóm. Khung phải, ghi có tác động, có cùng độ trải chặt trong nhóm nhưng bốn trung bình nhóm bị kéo ra xa nhau, leo từ mười hai đến hai mươi mốt. Độ trải trong nhóm gần như nhau ở hai khung; chỉ độ trải giữa nhóm lớn lên."}
Hai thí nghiệm giả định, mỗi thí nghiệm có bốn nhóm, mỗi nhóm năm cây. Ở khung (a) các trung bình nhóm đều nằm gần 15 xentimét. Ở khung (b) chúng leo từ 12 đến 21 xentimét. Độ tản bên trong một nhóm gần như nhau ở hai khung, nên các khoảng cách rộng giữa các trung bình ở khung (b) là do phân bón.
:::

::: check chk:f4-13-which-spread
Trong ví dụ xuyên suốt, trong mỗi nhóm năm cây chạy qua khoảng 4 xentimét, trong khi bốn trung bình nhóm chạy từ 13 đến 21. Độ trải nào là độ trải giữa nhóm và độ trải nào là độ trải trong nhóm, và trong hai cái cái nào lớn hơn ở đây?
:::

Độ trải trong nhóm đóng vai mà độ trải của nhóm đối chứng đã đóng với hai nhóm: nó là thước đo của biến thiên thường, lượng mà các trung bình sẽ tản ngay cả khi không có tác động của phân. Độ trải giữa nhóm là cái bạn đang thử. Khi một loại phân tác động, nó nâng độ trải giữa nhóm và để độ trải trong nhóm không đổi, vì nó dịch chuyển cả nhóm mà không thay đổi cách các cây của một nhóm khác nhau giữa chúng. Giữ độ trải trong nhóm cố định làm thước đo là chìa khoá của cả phép thử, và tỉ số của phần sau tựa vào nó.
