---
title: Bài tập
source: content/M2-metabolism/01-the-map-of-metabolism/exercises.md
source_hash: "352f64a9"
translator: agent:m2-ch01
reviewed_by: ""
---

Một sao là một bài ngắn, và ba sao là một dự án nhỏ.

::: exercise exr:m2-01-down-or-up {level=1 kind=context}
Với mỗi con đường, hãy nói nó thuộc dị hoá hay đồng hoá, và bạn đoán nó làm đầy hay làm rỗng chất mang nào.

1. Một hạt giống đổi dầu của nó thành acetyl-CoA.
2. Một con bò làm chất béo của sữa từ acetyl-CoA.
3. Một cơ đổi glycogen thành lactate.
4. Một vi khuẩn làm tryptophan từ những phân tử nhỏ hơn.
:::

::: exercise exr:m2-01-count-in-six-rows {level=1 kind=data}
Đây là sáu hàng của bộ dữ liệu `human-reactions` dưới dạng rút gọn. Các proton đã được bỏ ra.

| Những gì đi vào | Những gì đi ra |
| --- | --- |
| alanine, 2-oxoglutarate | pyruvate, glutamate |
| pyruvate, NADH | lactate, NAD⁺ |
| glucose, ATP | glucose 6-phosphate, ADP |
| oxaloacetate, acetyl-CoA, nước | citrate, coenzyme A |
| pyruvate, bicarbonate, ATP | oxaloacetate, ADP, phosphate |
| glutamate, NAD⁺, nước | 2-oxoglutarate, NADH, ammonium |

1. Với mỗi phân tử, hãy đếm xem nó đứng ở bao nhiêu hàng. Những phân tử nào đứng ở hai hàng trở lên?
2. Glucose đứng ở một hàng và pyruvate ở ba hàng. Hãy bỏ ATP, ADP, NAD⁺, NADH và nước ra, rồi vẽ sáu hàng thành một mạng nhỏ. Bạn sẽ bỏ phân tử nào để mạng rời thành nhiều mảnh nhất?
3. Vì sao sáu hàng được chọn không thể cho thấy một chất chuyển hoá thường gặp là như thế nào?
:::

::: exercise exr:m2-01-bath-and-lake {level=1 kind=computation}
1. Một bồn tắm chứa 150 lít, và mỗi phút có 10 lít chảy vào rồi chảy ra. Hãy tính thời gian luân chuyển và thời gian bán huỷ của nước trong bồn.
2. Phần nào của nước ban đầu còn lại sau nửa giờ?
3. Bạn mở vòi tới 20 lít mỗi phút, và dòng ra tăng tới cùng giá trị ấy. Điều gì xảy ra với mức nước và với thời gian luân chuyển?
:::

::: exercise exr:m2-01-sugar-lump {level=1 kind=computation}
Một viên đường là 3,42 gam sucrose, C₁₂H₂₂O₁₁, với khối lượng mol là \qty{342}{g/mol}.

1. Khi viên đường bị đốt hết, có bao nhiêu mol carbon dioxide đi ra? Khối lượng của chúng là bao nhiêu?
2. Cần bao nhiêu mol khí oxygen? Hãy viết phương trình trước.
3. Bao nhiêu gam nước được tạo ra? Hãy kiểm tra xem khối lượng ở hai phía có khớp không.
:::

::: exercise exr:m2-01-glucose-on-a-bicycle {level=2 kind=computation}
Một người nặng 70 kilôgam đạp xe. Giả sử glucose trong máu ở nguyên mức 4,0 gam, và dòng chảy qua nó gấp bốn lần giá trị lúc nghỉ, là \qty{169}{mg/min}.

1. Hãy tính thời gian luân chuyển của glucose trong máu khi đang đạp xe.
2. Gan chứa khoảng 100 gam đơn vị glucose dưới dạng glycogen [@wasserman2009]. Nó có thể nuôi dòng chảy này trong bao lâu, nếu không có gì khác giúp?
3. Dòng chảy vào máu dừng lại vì một lý do nào đó, còn các cơ vẫn lấy glucose ra với tốc độ cũ. Sau bao lâu thì một nửa glucose trong máu đã mất? Vì sao đây là một thời gian khác với thời gian bán huỷ của các phân tử đánh dấu?
:::

::: exercise exr:m2-01-share-that-is-left {level=2 kind=derivation}
Một bể ổn định cỡ $P$ có một dòng chảy $F$ đi qua, và nó được khuấy đều. Ở thời điểm 0 mọi phân tử trong bể đều được đánh dấu. Những phân tử mới thì không.

1. Hãy giải thích vì sao lượng dấu $M$ thay đổi $-F M / P$ trong một đơn vị thời gian.
2. Hãy chứng tỏ rằng $M(t) = P e^{-t/T}$ với $T = P/F$.
3. Hãy chứng tỏ rằng một nửa lượng dấu đã mất ở $T \ln 2$.
4. Thời gian trung bình mà một phân tử đánh dấu còn ở lại là tổng của mọi phần còn lại theo thời gian, $\int_0^\infty e^{-t/T}\,dt$. Hãy tính nó. Bây giờ một cái tên hay cho $T$ là gì?
:::

::: exercise exr:m2-01-mouse-fat-again {level=2 kind=data}
Hãy lấy bốn số trung bình của đàn chuột: 0,96, 0,63, 0,35 và 0,13 phần trăm nguyên tử ở ngày 0, 2, 4 và 6 [@schoenheimer1936].

1. Với mỗi bước hai ngày, hãy tính phần dấu còn lại ở cuối bước.
2. Hãy tính một thời gian bán huỷ từ mỗi bước trong ba bước.
3. Phần ấy có giữ nguyên từ bước này sang bước khác không? Hãy nêu một lý do sinh học và một lý do của phép đo khiến nó không nhất thiết phải thế.
4. Các nhóm lúc đầu nằm trong khoảng từ 0,72 đến 1,06. Nếu nhóm của ngày 6 đã bắt đầu ở 0,72, thời gian bán huỷ của nó sẽ là bao nhiêu?
:::

::: exercise exr:m2-01-how-many-rows {level=2 kind=estimation}
Bạn không có máy tính. Bạn phải rút ngẫu nhiên bao nhiêu hàng của bảng để biết phần của ATP, khoảng 0,106, chính xác tới 0,02? Độ bất định của một phần $p$ từ $n$ hàng là khoảng $\sqrt{p(1-p)/n}$. Bạn cần bao nhiêu hàng để thấy rằng pyruvate, với 0,015, hiếm hơn ATP? Có đáng dùng cả bảng đầy đủ không?
:::

::: exercise exr:m2-01-where-is-the-mark {level=2 kind=context}
Bạn cho tế bào glucose có carbon nặng ở đúng một chỗ. Hãy dùng @fig:m2-01-three-stages.

1. Dấu ở carbon 1. Bạn tìm thấy nó ở đâu trong các chất sau: pyruvate, carbon dioxide của chặng 2, acetyl-CoA?
2. Dấu ở carbon 3. Cùng câu hỏi ấy.
3. Dấu ở carbon 4. Pyruvate từ glucose này khác pyruvate của câu 2 như thế nào?
4. Một tế bào thải carbon dioxide có dấu nhanh khi glucose mang dấu ở carbon 3, và chậm khi glucose mang dấu ở carbon 1. Bạn kết luận gì?
:::

::: exercise exr:m2-01-only-an-exchange {level=2 kind=context}
Một người phản biện năm 1936 viết: "Không có chất béo nào di chuyển cả. Các nguyên tử deuterium đã nhảy từ chất béo sang nước của cơ thể, thế thôi."

1. Nếu người ấy đúng, bạn chờ đợi kết quả nào trong quả trứng của hộp bằng chứng?
2. Hãy lập kế hoạch cho một phép thử khác với chất béo mang carbon nặng thay cho deuterium. Người phản biện sẽ chờ đợi điều gì, và Schoenheimer cùng Rittenberg sẽ chờ đợi điều gì?
3. Người phản biện nói tiếp: "Vậy thì chỉ ở chuột nhắt mới thế." Bạn trả lời ra sao?
:::

::: exercise exr:m2-01-map-without-hubs {level=3 kind=data}
Hãy dùng bộ dữ liệu `human-reactions`. Bỏ ra mười cái tên đứng trong hơn một trăm phản ứng. Rồi lần lượt bỏ hai mươi cái tên hay gặp tiếp theo, từng tên một. Sau mỗi tên, hãy đếm xem có bao nhiêu phản ứng không còn tên nào ở phía đi vào hoặc ở phía đi ra. Làm như vậy với hai mươi cái tên chọn ngẫu nhiên. Vẽ cả hai đường cong lên một đồ thị. Sự khác biệt nói gì về tấm bản đồ, và nó không nói gì về một tế bào sống?
:::

::: exercise exr:m2-01-measure-a-flow {level=3 kind=derivation}
Glucose đánh dấu nhỏ giọt vào máu của một người tình nguyện với một tốc độ nhỏ không đổi $f$. Cơ thể đưa ra glucose không đánh dấu với tốc độ chưa biết $F$. Sau vài giờ, phần $s$ của glucose đánh dấu trong máu không thay đổi nữa. Hãy tìm $F$ từ $f$ và $s$. Rồi tìm xem bạn phải chờ bao lâu để $s$ nằm trong khoảng 5 phần trăm quanh giá trị cuối của nó, với một bể có thời gian luân chuyển 24 phút, và với một bể 90 phút. Vì sao những nghiên cứu như thế thường bắt đầu bằng một liều lớn hơn cho vào một lần?
:::

::: exercise exr:m2-01-your-own-crossroads {level=3 kind=context}
Hãy chọn một phân tử có ý nghĩa với bạn: caffeine, vitamin C, một mùi hương, một loại thuốc. Tìm nó trong Reactome, hoặc trong một cơ sở dữ liệu phản ứng miễn phí khác. Viết ra mỗi phản ứng có nó, cùng enzyme và căn phòng, rồi đi theo carbon của nó cho tới khi bạn đến một trong bốn ngã tư hoặc tới nước tiểu. Vẽ con đường của bạn lên một trang theo kiểu của tập này. Đánh dấu mỗi mũi tên mà bạn tìm được một thí nghiệm, và mỗi mũi tên mà bạn chỉ tìm được lời của cơ sở dữ liệu.
:::
