---
title: Bài tập
source: content/F7-laboratory-methods/10-joining/exercises.md
source_hash: "3dae4810"
translator: agent:f7-ch10
reviewed_by: ""
---

Một sao nghĩa là một bài toán ngắn, và ba sao nghĩa là một dự án nhỏ.

::: exercise exr:f7-10-a-thousandth-of-a-microgram {level=1 kind=computation}
Bạn có \qty{1}{ng} của một vòng dài 4 000 cặp chữ. Một cặp chữ nặng \qty{650}{g/mol}.

1. Có bao nhiêu vòng?
2. Cứ 10 000 vòng có một vòng mở đầu một khuẩn lạc. Bạn chờ đợi tất cả bao nhiêu khuẩn lạc?
3. Vì sao bạn chỉ trải một phần nhỏ số tế bào lên một đĩa?
:::

::: exercise exr:f7-10-two-lengths {level=1 kind=computation}
Một vòng dài 5 000 cặp chữ nhận một gene dài 900. Một enzyme cắt vòng một lần, 400 chữ trước đoạn chèn, và cắt gene một lần, 250 chữ sau điểm đầu của gene. Bạn được những mảnh nào nếu gene nằm đúng chiều, và những mảnh nào nếu nó bị ngược?
:::

::: exercise exr:f7-10-table-of-1973 {level=2 kind=data}
Năm 1973 người ta dùng hai vòng, một vòng có dấu chống tetracycline và một vòng có dấu chống kanamycin. Bảng cho số khuẩn lạc trên mỗi micrôgam DNA [@cohen1973; @cohenboyer1980].

| DNA | tetracycline | kanamycin | cả hai |
| --- | --- | --- | --- |
| vòng chưa cắt | 200 000 | 100 000 | 200 |
| đã cắt | 10 000 | 1 100 | 70 |
| đã cắt và nối bằng ligase | 12 000 | 1 300 | 570 |

1. Với mỗi hàng, hãy chia số ở cột "cả hai" cho số ở cột tetracycline.
2. Ở hàng thứ nhất chưa nối gì cả. Vì sao vẫn có khuẩn lạc trên đĩa có cả hai chất?
3. Hàng nào là đối chứng của ligase? Ligase làm thay đổi điều gì?
:::

::: exercise exr:f7-10-how-many-to-pick {level=2 kind=derivation}
Trên một đĩa, phần khuẩn lạc trắng đúng là $p$.

1. Hãy chỉ ra rằng bạn cần $n = \ln 0.05/\ln(1 - p)$ khuẩn lạc, làm tròn lên, để có khả năng 95 phần trăm được ít nhất một khuẩn lạc đúng.
2. Tính $n$ với $p = 0.9$, 0,5 và 0,2.
3. Bạn đã giả định điều gì về các khuẩn lạc?
:::

::: exercise exr:f7-10-a-word-in-the-gene {level=2 kind=estimation}
Gene *HSP104* có 2 727 cặp chữ. Từ của các enzyme cắt thường dùng đọc giống nhau trên cả hai sợi, nên mỗi chỗ chỉ tính một lần.

1. Bạn chờ đợi một từ sáu chữ nhất định có mặt trong gene bao nhiêu lần?
2. Khả năng nó hoàn toàn không có ở đó là bao nhiêu? Hãy dùng $e^{-m}$ với trung bình $m$.
3. Làm lại với một từ tám chữ. Vì sao người ta thích những enzyme có từ dài?
:::

::: exercise exr:f7-10-mistakes-in-a-long-gene {level=2 kind=computation}
Gene *HSP104*, có 2 727 cặp chữ, được sao chép qua 20 lần nhân đôi.

1. Bao nhiêu phần số dòng không có lỗi với Taq ($8.0 \times 10^{-6}$ cho mỗi chữ và mỗi lần nhân đôi), và bao nhiêu phần với Pfu ($1.3 \times 10^{-6}$)?
2. Bạn đọc ba dòng làm bằng Taq. Khả năng cả ba đều có lỗi là bao nhiêu?
3. Không phải chữ sai nào cũng làm protein thay đổi. Điều này đẩy câu trả lời của bạn về phía nào, nếu bạn chỉ quan tâm đến protein?
:::

::: exercise exr:f7-10-a-glowing-leaf {level=2 kind=context}
Một hình cho thấy lá của một cây đã biến đổi dưới ánh sáng xanh dương. Các gân lá sáng xanh lục, và phần còn lại thì tối. Chú thích viết: "Gene được biểu hiện ở gân lá (gene báo cáo là protein huỳnh quang xanh lục). Đối chứng: một chiếc lá chụp dưới ánh sáng trắng."

1. Đã đo cái gì?
2. Đối chứng được đưa ra cho bạn biết gì?
3. Thiếu hai đối chứng nào, và mỗi đối chứng thử cách giải thích nào khác?
:::

::: exercise exr:f7-10-blot-of-a-fusion {level=2 kind=data}
Tế bào làm ra một protein dung hợp gồm một protein 45 kDa và cái thùng xanh lục 27 kDa. Một bản thấm được làm với kháng thể nhận cái thùng. Một ví dụ với các số bịa ra:

| Làn | Vạch ở 72 kDa | Vạch ở 27 kDa |
| --- | --- | --- |
| tế bào không có protein dung hợp | 0 | 0 |
| protein dung hợp, mẻ cấy non | 95 | 5 |
| protein dung hợp, mẻ cấy già | 40 | 60 |

1. Ở mỗi mẻ cấy, bao nhiêu phần ánh sáng có thể đến từ những cái thùng rời, nếu hai dạng sáng như nhau?
2. Ở mẻ cấy già, ánh sáng trải khắp tế bào. Bạn nói được gì về chỗ của protein?
3. Làn thứ nhất để làm gì?
:::

::: exercise exr:f7-10-a-shelf-of-pieces {level=3 kind=derivation}
Trước khi có ai sao chép được một gene bằng mồi, người ta cắt toàn bộ DNA của nấm men thành từng mảnh, nối chúng vào vật chở, rồi tìm trong các khuẩn lạc. Hãy lấy những mảnh dài 10 000 cặp chữ và một bộ gene dài 12 068 000.

1. Khả năng $f$ để một khuẩn lạc chứa một chỗ nhất định của bộ gene là bao nhiêu?
2. Hãy chỉ ra rằng $N = \ln(1 - P)/\ln(1 - f)$ khuẩn lạc chứa chỗ ấy ít nhất một lần với khả năng $P$.
3. Tính $N$ với $P = 0.99$. Như vậy là bao nhiêu bộ gene, đặt nối đuôi nhau?
:::

::: exercise exr:f7-10-design-the-check {level=3 kind=context}
Một gene dài 1 500 cặp chữ được nối vào một vòng dài 4 000 bằng một enzyme, nên cả hai chiều đều xảy ra. Enzyme duy nhất khác mà bạn có không cắt vòng ở đâu cả và cắt gene một lần, cách chính giữa gene 100 chữ. Hãy thiết kế trên giấy một phép kiểm tra chiều. Hãy nói bạn chờ đợi những phân tử nào cho mỗi chiều, cho vòng rỗng và cho một ống mà phản ứng đã hỏng, và bạn cần những đối chứng nào.
:::

::: exercise exr:f7-10-spot-or-artefact {level=3 kind=context}
Một protein của nấm men có nhãn xanh lục ở đầu sau tạo một đốm trong mỗi tế bào. Một người nói protein tụ lại ở đó. Người khác nói các nhãn dính vào nhau.

1. Hãy lên kế hoạch ba thí nghiệm. Với mỗi thí nghiệm, hãy viết ra điều mà từng người trong hai người chờ đợi.
2. Thí nghiệm nào trong ba phân biệt hai người tốt nhất?
3. Kết quả nào sẽ cho thấy cả hai đều đúng một phần?
:::

::: exercise exr:f7-10-read-a-green-figure {level=3 kind=data}
Hãy tìm một bài báo mở có ảnh một protein phát sáng trong nấm men, trong giun hay trong một loài cây. Hãy viết một trang: Đó là gene báo cáo hay protein dung hợp? Cái vòng đã được kiểm tra thế nào? Có cho thấy cùng loại tế bào hay con vật mà không có gene xanh lục, với cùng thời gian phơi sáng không? Protein dung hợp có làm được việc của protein không? Có cách thứ hai để thấy chỗ ấy không? Bạn sẽ hỏi các tác giả điều gì, một cách lịch sự?
:::
