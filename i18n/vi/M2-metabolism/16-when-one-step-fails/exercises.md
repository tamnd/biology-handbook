---
title: Bài tập
source: content/M2-metabolism/16-when-one-step-fails/exercises.md
source_hash: "1f470c4d"
translator: agent:m2-ch16
reviewed_by: ""
---

Một sao là một bài ngắn, và ba sao là một dự án nhỏ.

::: exercise exr:m2-16-which-pool-rises {level=1 kind=context}
Với mỗi chỗ chặn, hãy nêu một chất tăng và một chất giảm. Dùng bản đồ của các chương trước.

1. Trong tế bào gan, glucose 6-phosphate không bỏ được phosphate của nó.
2. Pyruvate không đổi được thành acetyl-CoA.
3. Acid béo không vào được ti thể.
4. Chu trình urea dừng ở bước đầu tiên.
:::

::: exercise exr:m2-16-read-the-halo {level=1 kind=data}
Sau một đêm, các mẩu tròn có lượng đã biết trên một khay trông như sau. Các con số là bịa ra.

| Phenylalanine, mg trong một decilít | 2 | 4 | 8 | 12 |
| --- | --- | --- | --- | --- |
| Độ rộng của quầng, mm | 0 | 10 | 16 | 20 |

1. Em bé A có quầng 13 mm. Hãy ước lượng lượng chất.
2. Em bé B không có quầng. Bạn nói được gì về lượng chất?
3. Em bé C có quầng 24 mm. Vì sao bạn không nên kéo dài đường ấy? Tiếp theo bạn sẽ làm gì?
:::

::: exercise exr:m2-16-three-rows {level=1 kind=computation}
Dùng bảng của @lab:m2-16-one-in-how-many.

1. Tính tỉ lệ gọi đúng cho MCAD, cho VLCAD, và cho methylmalonic acid huyết và propionic acid huyết.
2. Chương trình đã xét nghiệm 1 000 334 em bé. Trong 100 000 em bé, bao nhiêu em được gọi lại dù không có bệnh?
:::

::: exercise exr:m2-16-sugar-for-ten-millimoles {level=1 kind=computation}
Một vi khuẩn không có oxygen cần 10 milimol ATP. Nó chỉ lấy ATP trên đoạn từ glucose tới pyruvate.

1. Nó cần bao nhiêu gam glucose với đường phân, và bao nhiêu với con đường Entner-Doudoroff?
2. *Zymomonas mobilis* dùng con đường thứ hai. Điều đó có nghĩa gì với tốc độ nó phải lấy đường vào, và với lượng ethanol nó làm ra?
:::

::: exercise exr:m2-16-half-the-tap {level=2 kind=derivation}
Dùng @mod:m2-16-two-exits với $a = 0.95$ và $b = 0.05$ cho mỗi giờ. Chất này là một chất tưởng tượng.

1. Lối chính bị đóng. Bể tăng lên bao nhiêu lần nếu dòng vào giữ nguyên?
2. Chứng tỏ rằng một chỗ chặn để lại phần $r$ của $a$ làm bể tăng lên $(a + b)/(r a + b)$ lần.
3. Tính giá trị này với $r = 0.5$ và với $r = 0.05$. Giá trị thứ nhất cho bạn biết gì về các thể mang?
4. Lối chính bị đóng. Dòng vào phải giảm còn bao nhiêu phần để bể chỉ gấp ba lần mức thông thường?
5. Nêu hai điều ở một đứa trẻ thật mà mô hình này bỏ qua.
:::

::: exercise exr:m2-16-how-many-carriers {level=2 kind=estimation}
Cứ 23 930 trẻ sơ sinh có một em mắc phenylketone niệu.

1. Cứ coi như cha mẹ gặp nhau ngẫu nhiên xét theo gene này. Khi ấy tỉ lệ trẻ sơ sinh có hai bản bị biến đổi là $q^2$, với $q$ là tỉ lệ các bản bị biến đổi. Hãy ước lượng $q$.
2. Bao nhiêu phần trong mọi người là thể mang?
3. Điều gì sai nếu bạn gộp một nước có 1 trong 4 500 với một nước có 1 trong 125 000?
:::

::: exercise exr:m2-16-formula-for-the-share {level=2 kind=derivation}
Một phần $p$ của mọi em bé có một bệnh. Xét nghiệm tìm ra phần $s$ của các em này, và nó sai ở phần $f$ của các em khác.

1. Chứng tỏ rằng giá trị tiên đoán dương là
$$ \frac{s p}{s p + f (1 - p)}. $$
2. Bệnh hiếm, và $s \approx 1$. Chứng tỏ rằng giá trị này là một nửa khi $f \approx p$.
3. Một phòng xét nghiệm muốn chín trong mười lần gọi là đúng, với một bệnh có tỉ lệ một trên 100 000. $f$ phải nhỏ đến đâu?
:::

::: exercise exr:m2-16-before-and-after {level=2 kind=data}
Vào một ngày nhất định, Thuỵ Điển đưa một xét nghiệm thứ hai trên cùng tấm thẻ vào dùng cho hai nhóm bệnh [@sorensen2020]. Tệp `second-test.csv` có các con số này.

| Nhóm | Khi nào | Số em bé | Gọi lại | Có bệnh |
| --- | --- | --- | --- | --- |
| methylmalonic acid huyết và propionic acid huyết | trước | 706 543 | 139 | 47 |
| methylmalonic acid huyết và propionic acid huyết | sau | 293 791 | 26 | 16 |
| homocystine niệu | trước | 706 543 | 13 | 1 |
| homocystine niệu | sau | 293 791 | 2 | 2 |

1. Tính tỉ lệ gọi đúng ở mỗi hàng.
2. Tính số lần gọi nhầm trên 100 000 em bé ở mỗi hàng.
3. "Với homocystine niệu, bây giờ lần nào xét nghiệm cũng đúng." Bạn nói gì?
4. Vì sao phép so sánh này yếu hơn một phép so sánh mà ở đó mỗi tấm thẻ được đọc theo cả hai cách?
:::

::: exercise exr:m2-16-three-muscles {level=2 kind=data}
Ba người bóp một quả bóng trong một phút. Máu từ cánh tay được đo trước và sau. Các giá trị là bịa ra, tính bằng milimol trong một lít.

| Người | Lactate trước | Lactate sau | Pyruvate trước | Pyruvate sau | Khi truyền glucose vào tĩnh mạch |
| --- | --- | --- | --- | --- | --- |
| A | 1,0 | 0,9 | 0,08 | 0,07 | bóp được lâu hơn |
| B | 1,0 | 1,2 | 0,08 | 0,60 | không đổi |
| C | 1,0 | 0,9 | 0,08 | 0,07 | không đổi |

1. Ở mỗi người, chỗ chặn nằm ở đâu trên bản đồ? Hãy nói bạn chắc đến đâu.
2. Bạn muốn có thêm phép đo nào cho C?
3. Vì sao một người thứ tư, không có chỗ chặn, cũng phải bóp?
:::

::: exercise exr:m2-16-ask-the-mother {level=2 kind=context}
Tháng 10 năm 1952, phenylalanine được cho trở lại vào thức ăn của một đứa trẻ, và mẹ em không được báo.

1. Nêu hai lý do của các bác sĩ, một về căn bệnh và một về người quan sát.
2. Lập kế hoạch cho một phép thử trả lời cùng câu hỏi ấy ngày nay. Ai phải biết điều gì, và ai phải đồng ý?
3. Kết quả nào sẽ làm bạn dừng phép thử ngay lập tức?
:::

::: exercise exr:m2-16-where-are-the-relatives {level=2 kind=data}
Một vi khuẩn có một con đường gồm bốn bước, từ A tới E. Với mỗi enzyme, bạn biết họ hàng gần nhất của nó trong cùng tế bào. Các dữ liệu là bịa ra.

| Bước | Họ hàng gần nhất | Amino acid giống nhau |
| --- | --- | --- |
| A tới B | một enzyme phân giải một loại đường | 41 phần trăm |
| B tới C | một enzyme làm ra một acid béo | 38 phần trăm |
| C tới D | enzyme của bước D tới E | 45 phần trăm |
| D tới E | enzyme của bước C tới D | 45 phần trăm |

1. Những bước nào ủng hộ Horowitz và những bước nào ủng hộ Jensen?
2. Cặp ở hai hàng cuối có giải thích được cả bằng ý của Jensen không?
3. Bạn muốn biết thêm điều gì về cặp ấy?
:::

::: exercise exr:m2-16-nine-changes-in-time {level=2 kind=estimation}
AtzA và TriA khác nhau ở chín trong 475 chỗ. Nhiều protein thay đổi khoảng một chỗ trong một nghìn chỗ sau mỗi triệu năm.

1. Hai chuỗi tách nhau, và cả hai tiếp tục thay đổi với tốc độ này. Mất bao lâu thì chúng khác nhau ở chín chỗ?
2. Atrazine khoảng bảy mươi tuổi. Hãy đưa ra hai cách giải thích hợp với kết quả của bạn.
3. Phát hiện nào sẽ giúp bạn chọn?
:::

::: exercise exr:m2-16-one-breath-in-a-spoon {level=2 kind=estimation}
Một người ở London thở ra một lần, vào năm 1908. Bao nhiêu nguyên tử carbon của hơi thở ấy nằm trong một gam đường mà một chiếc lá làm ra hôm nay?

Hãy dùng nửa lít không khí có 4 phần trăm carbon dioxide, 25 lít cho một mol khí, và 886 tỉ tấn carbon trong không khí (@est:m2-01-carbon-of-the-air). Cứ coi như hơi thở ấy đã trộn đều với toàn bộ không khí và không có gì khác được thêm vào hay lấy đi.
:::

::: exercise exr:m2-16-choose-five {level=3 kind=data}
Bạn ngồi trong hội đồng của một nước có 100 000 trẻ ra đời mỗi năm. Hội đồng trả tiền được cho năm nhóm bệnh.

1. Mở `recalls.csv`. Với mỗi nhóm, tính số trẻ dự kiến tìm ra và số lần gọi nhầm dự kiến trong mười năm.
2. Đặt ra các quy tắc lựa chọn trước khi bạn nhìn vào tên bệnh. Ngoài các con số, điều gì đáng kể?
3. Chọn năm nhóm và bảo vệ lựa chọn trên một trang. Nói rõ ai chịu thiệt vì lựa chọn của bạn.
:::

::: exercise exr:m2-16-another-block {level=3 kind=context}
Chọn một lỗi chuyển hoá bẩm sinh khác có một tổ chức của người bệnh.

1. Vẽ bước bị chặn với hai bước trước nó và hai bước sau nó. Dự đoán cái gì tăng và cái gì giảm. Rồi tra lại ở một nguồn mà bạn nêu tên được.
2. Đánh dấu những chỗ của @cmp:m2-16-where-help-enters mà ngày nay sự trợ giúp đi vào.
3. Đọc những gì người có bệnh đã công bố về cuộc sống của họ. Viết ra một điều mà hình vẽ của bạn không thể cho bạn biết.
:::
