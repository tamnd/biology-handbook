---
title: Bài tập
source: content/M2-metabolism/14-amino-acids-and-nucleotides/exercises.md
source_hash: "0953763e"
translator: agent:m2-ch14
reviewed_by: ""
---

Một sao là một bài ngắn, và ba sao là một dự án nhỏ.

::: exercise exr:m2-14-who-needs-what {level=1 kind=context}
Với mỗi sinh vật, hãy nói lysine và glycine có phải đến từ bên ngoài không.

1. *Escherichia coli* trong nước có glucose, ammonium và muối khoáng.
2. Một cây ngô.
3. Một con chuột cống non.
4. Một con rệp đậu Hà Lan mà vi khuẩn của nó đã bị diệt.
:::

::: exercise exr:m2-14-nitrogen-to-protein {level=1 kind=computation}
Trong bốn ngày không có valine, cân bằng của William Haines là +0,40, −1,26, −1,38 và −2,19 gam nitrogen [@rose1950]. Một gam nitrogen ứng với 6,25 gam protein.

1. Tổng của bốn ngày là bao nhiêu?
2. Như vậy là bao nhiêu protein?
3. Thịt có khoảng một phần năm là protein. Phần mất đi ứng với bao nhiêu thịt?
:::

::: exercise exr:m2-14-million-letters {level=1 kind=computation}
Một tế bào cần 10 triệu chữ A và 10 triệu chữ G. Một chữ A mới tốn 7 liên kết phosphate, một chữ G mới tốn 8, và một chữ cái được giữ lại tốn 2.

1. Mọi chữ cái tốn bao nhiêu khi tất cả đều mới?
2. Chúng tốn bao nhiêu khi 80 phần trăm của mỗi loại được giữ lại?
3. Còn lại phần nào của hoá đơn đầu?
:::

::: exercise exr:m2-14-move-two-names {level=2 kind=data}
Hãy lấy số bước từ @fig:m2-14-six-parents.

1. Tính số bước trung bình cho chín amino acid thiết yếu và cho mười một chất kia.
2. Hai trong mười một chất có con đường dài ở vi khuẩn, còn con người làm chúng theo một lối khác. Hãy bỏ chúng ra và tính trung bình của chín chất còn lại.
3. Cho biết trung vị của mỗi nhóm. Trong hai số, trung bình hay trung vị, bạn sẽ in số nào lên báo?
4. Kể tên một amino acid thiết yếu có ít bước hơn một chất không thiết yếu. Nó nói gì về quy tắc "đường dài thì mất"?
:::

::: exercise exr:m2-14-electrons-for-a-t {level=2 kind=derivation}
Một tế bào làm T bằng một nguyên tử carbon đi vào dưới dạng formate. Hãy dùng các con số của @ex:m2-14-electrons-on-the-ladder.

1. Bao nhiêu electron phải đi vào nguyên tử carbon từ formate tới nhóm methyl của T?
2. NADPH mang chúng tới ở hai phản ứng nào? Một trong hai xảy ra sau khi T đã được làm xong.
3. Giờ nguyên tử carbon đến từ serine. Mỗi chữ T cần bao nhiêu NADPH?
4. Từ các con số, hãy chỉ ra vì sao phản ứng của dUMP phải tạo dihydrofolate và không thể trả lại THF.
:::

::: exercise exr:m2-14-nitrogen-of-the-ring {level=2 kind=data}
Những con bồ câu được cho ammonium có nitrogen nặng, kèm theo glycine có nitrogen thường. Uric acid được cắt thành hai phần. Nitrogen 1 và 3 cộng chung có 0,712 phần trăm ¹⁵N thêm vào, và nitrogen 7 và 9 cộng chung có 0,548 phần trăm [@buchanan1948].

1. Ammonium nặng đánh dấu glutamine và aspartate trong cơ thể. Bạn chờ đợi ba nguyên tử nitrogen nào mang dấu của hai chất này?
2. Giả sử số 9 có cùng tỉ lệ như trung bình của 1 và 3. Khi đó số 7 có tỉ lệ bao nhiêu?
3. Vì sao nó thấp hơn, và vì sao nó không bằng không?
4. Những con bồ câu khác được cho cùng thứ ammonium ấy mà không có glycine. Hai cặp của chúng có tỉ lệ bằng nhau. Điều này cho biết thêm gì?
:::

::: exercise exr:m2-14-colder-than-the-toe {level=2 kind=computation}
Ở 37 độ, 6,8 miligam urate tan được trong một decilit, và ở 35 độ là 6,0 miligam [@ahn2021]. Khớp ngón chân cái đo được khoảng 32 độ.

1. Kẻ một đường thẳng qua hai giá trị. Nó cho giới hạn nào ở 32 độ?
2. Bây giờ hãy cho rằng giới hạn giảm cùng một *tỉ lệ* với mỗi độ. Bạn được giới hạn nào?
3. Hai câu trả lời hơi khác nhau. Chúng có gì chung, và vì sao bạn không nên đi tiếp tới 20 độ theo cách này?
:::

::: exercise exr:m2-14-roads-that-break {level=3 kind=derivation}
Hãy dựng một mô hình nhỏ về những con đường bị mất. Trong một thời gian dài, mỗi bước của một con đường có cùng khả năng bị hỏng, và một con đường mất đi khi một bước hỏng. Vậy một con đường có $n$ bước vẫn còn nguyên với xác suất $e^{-kn}$.

1. Lấy hai mươi con số của @fig:m2-14-six-parents. Hãy thử dần để tìm $k$ sao cho có thể chờ đợi mười một con đường còn nguyên.
2. Mô hình cho xác suất bị mất là bao nhiêu với alanine, với valine và với tryptophan?
3. Chín con đường đã mất có tổng cộng 78 bước. Hãy nêu hai điều mà mô hình bỏ ra và hình vẽ thì cho thấy.
4. Bạn cần dữ liệu nào để kiểm tra mô hình, và vì sao một nhóm động vật là chưa đủ?
:::

::: exercise exr:m2-14-sugar-on-a-thread {level=3 kind=data}
Hãy nhìn tinh thể lớn lên khi một chất lỏng nguội đi. Lấy hai cốc giống nhau, mỗi cốc 100 mililit nước ấm từ vòi. Khuấy đường vào cả hai, từng thìa một, cho tới khi có một ít nằm lại dưới đáy, rồi rót phần nước trong sang hai cốc sạch. Treo một sợi chỉ xù xì vào một cốc. Để cả hai đứng một tuần ở chỗ mát, và mỗi ngày ghi lại những gì bạn thấy.

1. Tinh thể xuất hiện trước ở cốc nào, và chúng nằm ở đâu?
2. Chất lỏng trong cốc kia ở dưới giới hạn, đúng giới hạn hay trên giới hạn? Làm sao bạn tìm ra điều đó với một hạt đường?
3. Phần nào ở đây thay cho ngón chân mát lạnh, và phần nào thay cho chỗ gồ ghề trong sụn? Hãy nêu một điểm mà cái cốc không giống một khớp.
:::
