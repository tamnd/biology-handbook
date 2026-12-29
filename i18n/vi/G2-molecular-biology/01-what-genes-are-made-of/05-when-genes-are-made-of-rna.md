---
title: Khi gene làm bằng RNA
source: content/G2-molecular-biology/01-what-genes-are-made-of/05-when-genes-are-made-of-rna.md
source_hash: "d215ec80"
translator: agent:g2-ch01
reviewed_by: ""
---

Lá thuốc lá đáng ra phải xanh đều. Chiếc lá này lại loang lổ những mảng sáng và mảng sẫm, và cả cây thấp bé. Nguyên nhân là một virus, *Tobacco mosaic virus*, virus khảm thuốc lá, gọi tắt là TMV. Xoa nhựa của chiếc lá này lên một chiếc lá khoẻ thì các mảng khảm lại hiện ra ở đó.

Các nhà hoá học thích virus này, vì trong lá bệnh có rất nhiều nó và vì nó đơn giản đến thế. Dưới kính hiển vi điện tử nó là một cái que cứng, dài \qty{300}{nm} và dày \qty{18}{nm} [@culver2002]. Hai loại phân tử tạo nên nó: nhiều bản của một protein nhỏ, và một chuỗi nucleic acid dài. Khi người ta thử nucleic acid ấy, nó không phải là DNA. Nó là RNA.

RNA là họ hàng gần của DNA. Đường của nó có thêm một nguyên tử oxygen, và thay cho base thymine nó có uracil. Chương 2, Chuỗi xoắn kép, cho thấy cả hai. Trong một tế bào, gene là DNA còn RNA có việc khác. Vậy gene của một virus hoàn toàn không có DNA là gì?

::: example ex:g2-01-rod-by-numbers (Cái que qua các con số)
RNA có 6 395 nucleotide [@goelet1982], và lớp vỏ có 2 130 bản của protein [@culver2002].

*Mỗi protein ứng với bao nhiêu nucleotide?* $6395/2130 = 3.0$. Mỗi protein giữ ba nucleotide, và như vậy RNA uốn lượn suốt chiều dài cái que.

*RNA chiếm bao nhiêu phần của cái que?* Một nucleotide trong RNA có khối lượng khoảng 321 đơn vị, và một protein vỏ khoảng 17 500 [@uniprottmvcoat]. Vậy RNA nặng $6395 \times 321 = 2.05 \times 10^{6}$ đơn vị, và vỏ nặng $2130 \times 17500 = 3.73 \times 10^{7}$. Phần của RNA là
$$ \frac{2.05}{2.05 + 37.3} = 0.052, $$
khoảng 5 phần trăm. Trong virus này, gene là một sợi mảnh trong một dây cáp nặng. Ai nói "chỉ có 5 phần trăm thôi, nên nó không thể quan trọng" thì đã sai.
:::

## Sợi RNA không có vỏ

::: evidence ev:g2-01-naked-rna (RNA không có protein vẫn khởi đầu được sự lây nhiễm)
*Câu hỏi.* RNA của TMV có thể khởi đầu sự lây nhiễm khi không có protein không?

*Phương pháp.* Năm 1956 Alfred Gierer và Gerhard Schramm ở Tübingen lấy protein ra khỏi virus và thử RNA trên lá thuốc lá.

*Đối chứng.* Các phép thử tìm virus nguyên vẹn và protein còn sót trong RNA.

*Kết quả.* Lá bị bệnh, và virus mới lại đầy đủ, có cả RNA lẫn vỏ. RNA trần yếu hơn nhiều so với cùng lượng RNA trong virus nguyên vẹn, chỉ có khoảng 2 phần trăm hoạt tính [@gierer1956] [@creager2022].

*Loại trừ.* Rằng muốn có protein vỏ mới thì phải có protein vỏ cũ đi cùng.

*Còn bỏ ngỏ.* Vì sao RNA trần yếu đến thế. Có một lí do dễ nêu: enzyme cắt RNA có ở gần như khắp nơi, và lớp vỏ ngăn chúng lại.
:::

Chúng tôi biết các chi tiết của công trình này từ một bài tổng quan về sau, và không phải từ chính bức thư năm 1956.

Hãy nhìn kết quả một lần nữa. Chỉ có RNA đi vào. Đi ra là RNA *và* đúng loại protein. Vậy RNA mang những gì cần để làm ra protein. Đó là điều chúng ta đòi hỏi ở một gene.

## Tráo vỏ

Heinz Fraenkel-Conrat ở Berkeley đi tới từ một phía khác. Năm 1955 Fraenkel-Conrat và Robley Williams đã tháo virus ra rồi ghép hai phần trở lại, và những cái que lây nhiễm được đã hình thành [@fraenkelconrat1955]. Đã ghép được một virus thì cũng ghép được các phần không cùng gốc. TMV có những chủng mà protein vỏ khác nhau ở các amino acid. Điều gì xảy ra với một virus có RNA của chủng này trong vỏ của chủng kia? @fig:g2-01-coat-swap cho thấy hai cặp như thế.

::: figure fig:g2-01-coat-swap {fig=g2-01-coat-swap width=1 alt="Hai hàng. Hàng 1: RNA của chủng A màu xám nhạt và vỏ của chủng B có chấm được ghép thành một que. Một mũi tên dẫn tới chiếc lá có các mảng. Các que mới có RNA của chủng A và vỏ trơn của chủng A. Hàng 2: RNA của chủng B và vỏ trơn của chủng A được ghép thành một que. Sau chiếc lá, các que mới có RNA của chủng B và vỏ có chấm của chủng B. Ở cả hai hàng, vỏ của các que mới theo RNA."}
Các virus lai. Ở cả hai hàng, vỏ mới là vỏ của chủng đã cho RNA. Lớp vỏ mà virus mang khi đi vào không để lại dấu vết nào ở con cháu.
:::

::: evidence ev:g2-01-mixed-viruses (Vỏ mới theo RNA)
*Câu hỏi.* Phần nào của virus quyết định con cháu của nó mang vỏ gì?

*Phương pháp.* RNA của một chủng được đặt vào vỏ của chủng khác, và virus lai được đưa lên lá. Người ta xem xét protein vỏ của các virus mới: các amino acid của nó, và kháng thể nào bám vào nó.

*Đối chứng.* Cũng làm như thế với RNA và vỏ của cùng một chủng.

*Kết quả.* Con cháu lần nào cũng có vỏ của chủng đã cho RNA [@fraenkelconrat1957] [@creager2022].

*Loại trừ.* Rằng protein vỏ được sao chép từ protein vỏ.

*Còn bỏ ngỏ.* Một chuỗi nucleotide quyết định thứ tự của các amino acid bằng cách nào. Chương 7, Mã di truyền, trả lời điều đó.
:::

Đây chính là mẹo của Griffith, ba mươi năm sau. Trộn hai loại có thể phân biệt được, rồi xem tính trạng của loại nào hiện ra. Năm 1928 đó là típ vỏ của một vi khuẩn. Ở đây đó là vỏ của một virus. Bạn có thể đọc @fig:g2-01-coat-swap như một phép lai trong Tập G1, với một bên cho RNA và bên kia cho vỏ.

## Bây giờ chúng ta nói được gì

::: principle prin:g2-01-nucleic-acid (Gene là nucleic acid) {scope="mọi tế bào đã biết, và các virus đã được khảo sát cho tới nay" evidence=ev:g2-01-blender}
Gene làm bằng nucleic acid. Trong mọi tế bào đã biết, gene là DNA. Ở virus, gene là DNA hoặc RNA, tuỳ loại virus.
:::

Điều này dựa trên nhiều thứ hơn hẳn ba thí nghiệm cũ. Phép thử mạnh nhất lật ngược câu hỏi: làm ra DNA từ trình tự base của nó, không cần bố mẹ, rồi xem nó có hoạt động không. Năm 2010 một nhóm ở Hoa Kỳ dựng cả một nhiễm sắc thể vi khuẩn gồm 1,08 triệu cặp base, từ một trình tự trong máy tính. Nó thay chỗ cho DNA của một vi khuẩn họ hàng. Các tế bào mọc lên có những tính trạng được viết trong DNA mới, và truyền chúng đi tiếp [@gibson2010]. Ở đó không ai còn nghi ngờ về một vết gene làm bằng protein.

Nguyên lí này có một đường biên, và biết nó thì có ích. Đôi khi một tính trạng được truyền đi mà trình tự DNA không đổi, như Tập G7 sẽ kể. Và vài protein, các prion, có thể ép hình dạng của mình lên những phân tử cùng loại. Cả hai đều không tạo ra gene mới, và cả hai đều cần một gene cho những phân tử mà chúng tác động.

Ba thí nghiệm chưa chạm tới câu hỏi lớn nhất. Chúng ta biết gene làm bằng gì. Làm sao một chuỗi gồm bốn loại nucleotide mang được một tính trạng, và nó được sao chép thế nào? Muốn trả lời thì phải biết hình dạng của nó, và Chương 2 bắt đầu ở đó.

::: check chk:g2-01-two-per-cent
RNA trần có khoảng 2 phần trăm hoạt tính của virus nguyên vẹn. Một người hoài nghi nói: "Vậy 98 phần trăm của gene là protein." Câu đó sai ở đâu?
:::

::: check chk:g2-01-coat-of-offspring
Một virus lai có RNA của chủng B và vỏ của chủng A. Con cháu của nó lây nhiễm một chiếc lá thứ hai. Các virus trong chiếc lá thứ hai có vỏ gì?
:::

::: check chk:g2-01-same-design
Hãy nêu điểm chung giữa thí nghiệm với các virus lai và thí nghiệm của Griffith, và một điểm mà thí nghiệm sau cho biết nhiều hơn.
:::
