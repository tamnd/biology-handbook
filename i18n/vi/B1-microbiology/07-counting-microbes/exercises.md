---
title: Bài tập
source: content/B1-microbiology/07-counting-microbes/exercises.md
source_hash: "95ba0aa8"
translator: agent:b1-ch07
reviewed_by: ""
---

Một sao nghĩa là một bài toán ngắn, và ba sao nghĩa là một dự án nhỏ. Bài nào dùng số đặt ra thì có nói rõ. Mọi bài đều làm trên giấy hoặc với đồ khô. Không bài nào yêu cầu bạn nuôi vi sinh vật.

::: exercise exr:b1-07-four-squares {level=1 kind=computation}
Trong một buồng đếm cao \qty{0.1}{mm}, bạn đếm được tổng cộng 72 tế bào nấm men trong bốn ô vuông cạnh \qty{0.2}{mm} (số đặt ra).

1. Có bao nhiêu tế bào trong một mililit?
2. Độ lệch chuẩn của số đếm lớn bao nhiêu, tính bằng tế bào và theo phần trăm?
:::

::: exercise exr:b1-07-pick-the-way {level=1 kind=context}
Hãy chọn cách đếm tốt nhất cho mỗi câu hỏi, và nêu một lí do.

1. Một chủng nấm men thuần khiết mọc nhanh đến đâu trong một buổi chiều?
2. Có bao nhiêu tế bào, chết hay sống, lơ lửng trong một cái hồ?
3. Một loại sữa chua có giữ được số CFU mà nhãn của nó hứa không?
4. Những loại vi khuẩn nào sống trong một suối nước nóng, khi không ai nuôi được chúng?
:::

::: exercise exr:b1-07-row-of-tubes {level=1 kind=computation}
Một mẫu có 3 000 000 CFU trong một mililit (số đặt ra). Bạn làm các ống từ $10^{-1}$ đến $10^{-5}$ và cho \qty{0.1}{mL} của mỗi ống lên một đĩa. Hãy vẽ dãy ấy, và viết dưới mỗi đĩa số khuẩn lạc bạn chờ đợi. Bạn đếm được những đĩa nào?
:::

::: exercise exr:b1-07-two-tubes-six-plates {level=2 kind=data}
Sáu đĩa, mỗi đĩa nhận \qty{0.1}{mL} (số đặt ra).

| Ống | Đĩa 1 | Đĩa 2 | Đĩa 3 |
| --- | --- | --- | --- |
| $10^{-4}$ | 212 | 187 | 201 |
| $10^{-5}$ | 24 | 17 | 15 |

1. Tính số CFU trong một mililit từ ba đĩa của mỗi ống.
2. Cả sáu đĩa gộp lại chứa bao nhiêu mililit của mẫu chưa pha loãng? Dùng con số này để rút ra một kết quả từ mọi khuẩn lạc.
3. Cho kết quả ấy cùng với độ lệch chuẩn của nó. Bạn in bao nhiêu chữ số?
4. Vì sao cách này tốt hơn lấy trung bình của hai kết quả ở câu 1?
:::

::: exercise exr:b1-07-two-plates-differ {level=2 kind=derivation}
Hai đĩa đến từ cùng một ống, và mỗi số đếm có phương sai $m$, bằng trung bình của nó.

1. Phương sai của những thứ độc lập thì cộng lại, kể cả với một hiệu. Hãy chứng tỏ rằng hiệu của hai số đếm có độ lệch chuẩn $\sqrt{2m}$.
2. Tổng của hai số đếm thay cho $2m$ khá tốt. Hãy thử hai cặp: 100 và 125, rồi 100 và 160. Hai số của mỗi cặp cách nhau bao nhiêu độ lệch chuẩn?
3. Với cặp nào bạn sẽ đi tìm một nguyên nhân?
:::

::: exercise exr:b1-07-wells-without-growth {level=2 kind=estimation}
Một phép đếm trực tiếp cho biết phải pha loãng nước hồ thế nào để mỗi giếng nhận trung bình 2 tế bào. Bạn cho nước ấy vào 96 giếng. Sau bốn tuần, 83 giếng không có gì mọc. Đây là số đặt ra.

1. Trung bình mỗi giếng có bao nhiêu tế bào *mọc được*?
2. Phần nào của các tế bào có thể mọc ở đây?
3. Một người bạn nói: 13 trong 96 giếng có mọc, vậy 13,5 phần trăm tế bào mọc được. Chỗ sai ở đâu?
:::

::: exercise exr:b1-07-razumovs-sewage {level=2 kind=data}
Những cặp số của Razumov, tính bằng vi khuẩn trong mỗi xentimét khối [@razumov1932].

| Nước | Kính hiển vi | Đĩa |
| --- | --- | --- |
| nước thải đi vào một bể lọc | 288 000 000 | 1 800 000 |
| cũng nước thải ấy khi ra khỏi bể | 140 000 000 | 280 000 |
| hồ Mauzly, gần bờ bắc | 236 000 | 310 |
| hồ Urgun | 1 577 000 | 76 |

1. Trong mỗi thứ nước, có bao nhiêu tế bào ứng với một khuẩn lạc?
2. Bể lọc đã làm giảm mỗi số đếm bao nhiêu lần?
3. Có người định khen bể lọc trên báo. Người ấy sẽ dùng số đếm nào? Còn bạn sẽ viết gì?
4. Hãy đề nghị một lí do vì sao số đếm trên đĩa giảm nhiều hơn số đếm trực tiếp.
:::

::: exercise exr:b1-07-from-reads-to-cells {level=2 kind=computation}
Một mẫu có 2 000 000 bản sao của gene 16S trong một mililit. Các đoạn đọc gồm 56 phần trăm loại A (7 bản sao trong mỗi tế bào), 24 phần trăm loại B (2 bản sao) và 20 phần trăm loại C (1 bản sao). Đây là số đặt ra.

1. Có bao nhiêu tế bào của mỗi loại trong một mililit?
2. Tỉ lệ của các tế bào là bao nhiêu?
3. Loại nào dẫn đầu theo đoạn đọc, và loại nào dẫn đầu theo tế bào?
:::

::: exercise exr:b1-07-best-window {level=3 kind=derivation}
Một đĩa có $N$ khuẩn lạc có sai số do may rủi là $100/\sqrt{N}$ phần trăm. Giả sử nó còn mất những khuẩn lạc nấp sau khuẩn lạc khác, bằng $N/38$ phần trăm, như trong mô hình của @fig:b1-07-luck.

1. Lập một bảng gồm cả hai sai số cho $N = 30$, 100, 200, 300 và 600.
2. Lấy căn bậc hai của tổng các bình phương làm sai số chung. Với $N$ nào thì nó nhỏ nhất? Hãy dùng giải tích hoặc thử các giá trị.
3. Khuẩn lạc của một loại khác rộng gấp đôi, nên phần mất đi lớn gấp bốn. Con số tốt nhất dời đến đâu?
4. Kết quả của bạn nói gì về "30 đến 300" như một quy tắc cho mọi vi sinh vật?
:::

::: exercise exr:b1-07-rest-or-hunger {level=3 kind=context}
Trong một cái hồ, một trong 5 000 tế bào tạo khuẩn lạc trên đĩa thường dùng. Có hai ý: (a) phần lớn các tế bào kia đã chết, (b) phần lớn các tế bào kia đang sống và không ưa cái đĩa. Hãy lập trên giấy một nghiên cứu mà một phòng thí nghiệm về hồ có thể làm để phân biệt hai ý ấy.

1. Nêu ít nhất hai phép đo của chương này, và nói mỗi ý tiên đoán gì cho từng phép đo.
2. Bạn cần những đối chứng nào?
3. Kết quả nào sẽ cho thấy cả hai ý đều đúng một phần?
:::

::: exercise exr:b1-07-two-yoghurts {level=3 kind=context}
"Sữa chua của chúng tôi có số vi khuẩn sống gấp mười lần nhãn B," một quảng cáo nói. Dòng chữ nhỏ của nó ghi 500 000 000 tế bào trong một gam, đếm bằng máy đếm tế bào theo dòng chảy, vào ngày đóng hộp. Với nhãn B nó ghi 50 000 000 CFU trong một gam, đếm trên đĩa, vào cuối hạn dùng. Đây là số đặt ra.

1. Liệt kê mọi điểm khác nhau giữa hai số đếm.
2. Mỗi điểm đẩy phép so sánh về phía nào?
3. Viết ra phép thử có thể giải quyết câu hỏi một cách công bằng, với số hộp và số đĩa.
:::

::: exercise exr:b1-07-lentils-in-rice {level=3 kind=estimation}
Một dự án với đồ ăn khô. Trộn một thìa nhỏ đậu lăng sẫm màu vào một kilôgam gạo trắng, và trộn thật kĩ. Lấy lần lượt 30 thìa gạt bằng, đếm số hạt đậu trong mỗi thìa, rồi đổ thìa ấy trở lại và trộn lại trước khi lấy thìa tiếp theo.

1. Tính trung bình và phương sai của 30 số đếm. Chúng gần nhau đến đâu?
2. Dùng hồ bột mì dán một số hạt đậu thành từng cục năm hạt, và để khô. Làm lại 30 thìa. Trung bình và phương sai thay đổi thế nào?
3. Trường hợp nào giống một mẻ cấy gồm tế bào rời, và trường hợp nào giống một mẻ cấy gồm các chuỗi?

Hãy để chỗ gạo có đậu dán hồ xa bếp, và sau đó đem ủ phân.
:::
