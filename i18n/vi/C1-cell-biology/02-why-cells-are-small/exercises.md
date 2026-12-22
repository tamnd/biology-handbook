---
title: Bài tập
source: content/C1-cell-biology/02-why-cells-are-small/exercises.md
source_hash: 8fe53589
translator: agent:vi-c1-02
reviewed_by: ""
---

Một sao nghĩa là một bài toán ngắn, và ba sao nghĩa là một dự án nhỏ. Hãy viết các con số kèm đơn vị của chúng, và hỏi ở mỗi kết quả: điều này có thể đúng với một tế bào sống không?

::: exercise exr:friend-and-elephant {level=1 kind=context}
Một người bạn nói: "Con voi chắc phải có những tế bào khổng lồ. Nhìn nó kìa!" Hãy trả lời trong ba câu. Nói điều gì là đúng, nêu bằng chứng cho nó, và nêu một loại tế bào mà bạn của bạn đúng được một chút.
:::

::: exercise exr:two-balls {level=1 kind=computation}
Một tế bào hình cầu rộng \qty{10}{\micro m} và một tế bào khác rộng \qty{100}{\micro m}. Hãy tính diện tích bề mặt, thể tích và tỉ lệ diện tích bề mặt trên thể tích của mỗi tế bào. Trong ba con số, con số nào sẽ làm tế bào lớn lo lắng?
:::

::: exercise exr:small-molecule {level=1 kind=computation}
Một phân tử nhỏ có $D = \qty{1000}{\micro m^2/s}$ trong nước. Dùng $t = L^2/(2D)$.

1. Nó cần bao lâu để băng qua một tế bào rộng \qty{10}{\micro m}?
2. Nó cần bao lâu cho \qty{1}{cm} nước yên?
3. Bạn cho đường vào một tách trà và không khuấy. Các con số của bạn nói gì về cái thìa?
:::

::: exercise exr:two-jellies {level=1 kind=data}
@fig:exr-two-jellies cho thấy độ sâu của cùng một phẩm màu trong hai loại thạch, A và B. Các con số được dựng ra cho bài toán này.

1. Đọc bình phương độ sâu ở 8 giờ cho mỗi loại thạch. Màu đã đi được bao xa trong mỗi loại?
2. Độ dốc của mỗi đường là $2D$. Hãy tìm cả hai giá trị của $D$ theo mm² trên giờ.
3. Loại thạch nào được làm với nhiều gelatine hơn? Hãy nói vì sao bạn nghĩ vậy.
4. Sau 20 giờ, đường A uốn cong và trở nên phẳng. Hãy nêu một lí do liên quan tới cái bát, chứ không liên quan tới bước đi.
:::

::: figure fig:exr-two-jellies {fig=c1-02-exr-two-jellies width=0.65 alt="Một đồ thị với thời gian từ 0 tới 10 giờ theo chiều ngang và bình phương độ sâu từ 0 tới 20 milimét vuông theo chiều dọc. Hai đường thẳng bắt đầu từ gốc. Đường A đi qua 16 ở 8 giờ. Đường B đi qua 4 ở 8 giờ."}
Bình phương độ sâu của một phẩm màu theo thời gian, trong các loại thạch của @exr:two-jellies.
:::

::: exercise exr:tracks-lost {level=1 kind=context}
Một loại thuốc tháo rời các đường ray mà các động cơ của một tế bào thần kinh đi trên đó. Nó không chạm tới khuếch tán, và nó tới được mọi tế bào thần kinh của cơ thể. Các tế bào thần kinh nào chịu thiệt trước: các tế bào của não với cánh tay ngắn, các tế bào kết thúc ở bàn tay, hay các tế bào kết thúc ở bàn chân? Phần nào của tế bào chịu thiệt trước? Hãy nêu lí do của bạn.
:::

::: exercise exr:giant-in-the-news {level=1 kind=context}
Một dòng tít về *Thiomargarita magnifica* nói: "Vi khuẩn khổng lồ phá vỡ các định luật vật lí." Hãy đọc lại @org:t-magnifica. Phần nào của dòng tít là sai? Hãy viết một dòng tít tốt hơn, nhiều nhất mười từ.
:::

::: exercise exr:swollen-red-cell {level=2 kind=computation}
Bạn cho một hồng cầu người vào nước ít muối. Nước đi vào tế bào. Màng uốn cong, nhưng nó hầu như không giãn, nên diện tích bề mặt của nó giữ ở \qty{149}{\micro m^2}.

1. Tế bào có hình dạng nào khi nó chứa nhiều nhất có thể?
2. Hãy tính bán kính và thể tích của hình dạng đó. Thể tích \qty{99}{\micro m^3} đã tăng theo hệ số nào?
3. Điều gì xảy ra khi còn nhiều nước hơn đi vào? Và điều gì sẽ xảy ra sớm hơn trong một tế bào của bé gái ở @case:round-red-cells?
:::

::: exercise exr:food-to-spare {level=2 kind=derivation}
Gọi $R$ là bán kính lớn nhất của @thm:largest-fed-cell. Hãy chứng tỏ rằng một tế bào hình cầu bán kính $r$ được cung cấp lượng thức ăn gấp $(R/r)^2$ lần lượng nó cần. Rồi dùng kết quả cho tế bào ung thư ở @ex:oxygen-limit.
:::

::: exercise exr:long-rod {level=2 kind=derivation}
Một thanh có bán kính $r$ và chiều dài $L$, và $L$ lớn hơn $r$ rất nhiều. Bỏ qua hai đầu của nó.

1. Hãy chứng tỏ rằng tỉ lệ diện tích bề mặt trên thể tích của nó là $2/r$.
2. Nhiều vi khuẩn là những thanh dài ra chứ không dày lên. Tỉ lệ đó xảy ra chuyện gì trong khi chúng lớn lên?
3. Một hình cầu và một thanh dài có cùng bán kính. Cái nào có nhiều da hơn so với thể tích của nó?
:::

::: exercise exr:cold-jelly {level=2 kind=context}
"Khuếch tán có chậm hơn khi lạnh không?" Hãy lập kế hoạch thí nghiệm với thạch của @lab:dye-in-gel. Nói bạn thay đổi cái gì, giữ nguyên cái gì, bạn cần bao nhiêu khối và bát, và đối chứng của bạn là gì. Cũng hãy nói bạn sẽ thấy gì nếu câu trả lời là có, và thấy gì nếu câu trả lời là không.
:::

::: exercise exr:two-onions {level=2 kind=context}
Một lớp học đo 100 tế bào biểu bì của một củ hành lớn và 100 tế bào của một củ hành nhỏ. Các trung bình là 330 và \qty{290}{\micro m}, và mỗi trung bình có một sai số chuẩn \qty{5}{\micro m}. Lớp viết: "Chúng tôi đã chứng tỏ rằng hành tây lớn có tế bào lớn hơn." Điều này có suy ra được không? Hãy tìm hai lỗi, và nói cách sửa nghiên cứu với cùng số tế bào được đo.
:::

::: exercise exr:which-control {level=2 kind=data}
Đây là các kết quả dựng ra cho nấm men của @ev:large-yeast. Mỗi con số là tỉ lệ tế bào phân chia trong vòng ba giờ sau khi chúng được làm nguội.

| Nhóm | Thời gian không phân chia | Kích thước | Tỉ lệ phân chia |
| --- | --- | --- | --- |
| A | không có | bình thường | 95 phần trăm |
| B | 6 giờ | lớn | 30 phần trăm |
| C | 6 giờ | giữ nhỏ | 90 phần trăm |

1. Bạn phải so sánh hai nhóm nào để kiểm tra tác động của kích thước? Hai nhóm nào kiểm tra tác động của thời gian chờ?
2. Bạn kết luận gì?
3. Giả sử C đã là 30 phần trăm. Khi đó bạn sẽ kết luận gì?
:::

::: exercise exr:count-an-elephant {level=2 kind=estimation}
Một người nặng \qty{70}{kg} có khoảng 36 nghìn tỉ tế bào.

1. Một con voi nặng \qty{4800}{kg} có bao nhiêu tế bào? Hãy nói bạn dùng ý nào của chương này, và một lí do vì sao câu trả lời là thô.
2. Giả sử con voi lớn trong 25 năm. Trung bình nó phải thêm bao nhiêu tế bào mới trong mỗi giây? Đây chỉ là phần tăng thêm. Nó còn phải thay thế các tế bào chết đi.
:::

::: exercise exr:half-blue {level=2 kind=computation}
Trong kết quả mô phỏng của @lab:dye-in-gel, viền xanh sâu \qty{2.8}{mm} sau 4 giờ, trong các khối thuộc mọi cỡ. Với cạnh $a$ nào thì đúng một nửa thể tích là xanh? Hãy kiểm tra câu trả lời của bạn với các phần của những khối 2 và 3 xentimét.
:::

::: exercise exr:the-late-ones {level=3 kind=computation sim=crossing}
Một tế bào thường phải chờ các phân tử chậm nhất chứ không phải chờ trung bình. Hãy chạy mô phỏng, và tìm thời gian mà sau đó 95 trong 100 phân tử đã đi từ tâm một hình cầu tới bề mặt của nó. Chia nó cho thời gian trung bình. Con số này có phụ thuộc vào kích thước của hình cầu không? Tế bào bán kính \qty{5}{\micro m} chờ bao lâu cho 95 trong 100 protein với $D = \qty{10}{\micro m^2/s}$?
:::

::: exercise exr:when-to-stir {level=3 kind=derivation}
Một dòng chảy mang một phân tử qua chiều dài $L$ với tốc độ $v$. Khuếch tán sẽ mang nó tới đó trong thời gian $L^2/(2D)$.

1. Hãy tìm chiều dài mà ở đó hai thời gian bằng nhau.
2. Một dòng chảy có tốc độ \qty{5}{\micro m/s}. Hãy tính chiều dài này cho oxygen, cho một protein, và cho một túi hàng nhỏ với $D = \qty{0.01}{\micro m^2/s}$.
3. Một tế bào bình thường rộng \qty{20}{\micro m}. Với cái nào trong ba cái đó thì việc có động cơ trong một tế bào như vậy là hữu ích?
:::

::: exercise exr:who-escapes {level=3 kind=data}
Mở tập dữ liệu `cell-sizes`.

1. Với mỗi tế bào mà bảng gọi là hình cầu, hãy tính một protein với $D = \qty{10}{\micro m^2/s}$ cần bao lâu để đi từ tâm tới bề mặt.
2. Vẽ thời gian theo bán kính, với luỹ thừa của mười trên cả hai trục. Bạn trông đợi độ dốc nào, và bạn tìm được độ dốc nào? Vì sao đây không phải là một phép thử của định luật khuếch tán?
3. Hình cầu của *Thiomargarita namibiensis* gần lớn bằng một trứng ếch, và nó không phải là một quả trứng. Một protein sẽ cần bao lâu từ tâm của nó? Ghi chú trong bảng nói cái gì lấp đầy phần giữa của tế bào này. Hãy dùng điều đó để nói vì sao con số không quan trọng.
:::

::: exercise exr:genes-or-skin {level=3 kind=context}
Trong @ev:large-yeast, các tế bào lớn gặp rắc rối. Hai ý có thể giải thích điều đó. Ý thứ nhất, một bộ gene không thể phục vụ ngần ấy tế bào chất. Ý thứ hai, có quá ít da cho thể tích. Hãy lập kế hoạch một thí nghiệm có thể phân biệt hai ý. Nói mỗi ý tiên đoán gì, bạn so sánh các tế bào nào, và kết quả nào sẽ khiến bạn từ bỏ mỗi ý.
:::
