---
title: Tổng của các bước
source: content/F2-chemistry-for-biology/10-heat/05-the-sum-of-steps.md
source_hash: e830dc83
translator: agent:f2-ch10
reviewed_by: ""
---

Một số biến thiên enthalpy khó đo trực tiếp. Lấy sự cháy của carbon thành carbon monoxide, $\mathrm{C} + \frac{1}{2}\mathrm{O_2} \rightarrow \mathrm{CO}$. Bạn không thể chạy nó một cách sạch sẽ: cho carbon một ít oxygen và bạn được một hỗn hợp carbon monoxide và carbon dioxide, không bao giờ một mình chất nào. Nên biến thiên enthalpy của nó không thể đọc thẳng từ một nhiệt lượng kế. Vậy mà nó có một giá trị xác định, và bạn có thể tìm ra nó mà không bao giờ phải chạy phản ứng. Lối đi là một quy tắc do Germain Hess tìm ra năm 1840.

::: definition def:f2-10-hess-law (Định luật Hess) {lean="none: một định luật của hoá học, phát biểu ở đây bằng lời"}
**Định luật Hess** nói rằng biến thiên enthalpy của một phản ứng là như nhau bất kể phản ứng đi theo đường nào, trong một bước hay trong nhiều bước. Vậy nếu một phản ứng có thể viết thành tổng của hai hay nhiều bước, thì biến thiên enthalpy của nó là tổng các biến thiên enthalpy của những bước ấy.
:::

Lí do là enthalpy là một hàm trạng thái: nó chỉ phụ thuộc vào trạng thái mà một hệ đang ở, chứ không vào cách nó tới đó. Các sản phẩm giữ một enthalpy cố định và các chất phản ứng giữ một enthalpy cố định, nên hiệu giữa chúng, biến thiên enthalpy, cũng cố định. Đường đi không quan trọng. Nó giống độ cao leo được giữa hai thị trấn: như nhau dù bạn đi con đường ngắn và dốc hay con đường dài và thoải, vì nó chỉ phụ thuộc vào nơi bạn xuất phát và nơi bạn kết thúc.

Điều này cho phép bạn dựng phản ứng bạn muốn từ những phản ứng bạn biết. Hai phản ứng với carbon và oxygen thì dễ đo, và từ chúng phản ứng khó sẽ theo ra.

::: example ex:f2-10-hess-co (Biến thiên enthalpy của sự cháy carbon thành carbon monoxide)
Hai biến thiên enthalpy đã biết từ nhiệt lượng kế [@flowers2019]:

- cháy carbon hoàn toàn thành carbon dioxide, $\mathrm{C} + \mathrm{O_2} \rightarrow \mathrm{CO_2}$, cho \qty{-394}{kJ/mol};
- cháy carbon monoxide thành carbon dioxide, $\mathrm{CO} + \frac{1}{2}\mathrm{O_2} \rightarrow \mathrm{CO_2}$, cho \qty{-283}{kJ/mol}.

Phản ứng bạn muốn, $\mathrm{C} + \frac{1}{2}\mathrm{O_2} \rightarrow \mathrm{CO}$, là phản ứng thứ nhất với phản ứng thứ hai chạy ngược: cháy carbon suốt đường tới carbon dioxide, rồi lùi lại từ carbon dioxide về carbon monoxide. Chạy một phản ứng ngược lại thì đổi dấu biến thiên enthalpy của nó. Vậy theo định luật Hess, biến thiên enthalpy bạn muốn là phản ứng thứ nhất trừ phản ứng thứ hai.
$$ \qty{-394}{kJ/mol} - (\qty{-283}{kJ/mol}) = \qty{-111}{kJ/mol}. $$
Vậy $\mathrm{C} + \frac{1}{2}\mathrm{O_2} \rightarrow \mathrm{CO}$ cho \qty{-111}{kJ/mol}, một phản ứng không ai chạy sạch được, lại đo được mà không hề chạy nó. @fig:f2-10-hess-cycle vẽ ba phản ứng thành một tam giác: hai đường từ carbon tới carbon dioxide toả ra cùng một tổng.
:::

::: figure fig:f2-10-hess-cycle {fig=f2-10-hess-cycle width=0.9 alt="Một tam giác gồm ba mức năng lượng cho sự cháy carbon. Mức trên cùng là carbon cộng oxygen. Một mũi tên dài đi xuống dọc cạnh phải tới thẳng mức dưới cùng, carbon dioxide, đánh dấu âm 394 kilôjun trên mol. Bên trái, hai mũi tên ngắn hơn đi qua một mức giữa, carbon monoxide: mũi tên thứ nhất từ đỉnh tới mức giữa đánh dấu âm 111 kilôjun trên mol, mũi tên thứ hai từ mức giữa tới đáy đánh dấu âm 283 kilôjun trên mol. Hai bước bên trái cộng lại bằng một bước bên phải."}
Hai đường từ carbon tới carbon dioxide. Đường trực tiếp cho \qty{-394}{kJ/mol}. Đường qua carbon monoxide cho \qty{-111}{kJ/mol} rồi \qty{-283}{kJ/mol}, cộng lại thành cùng \qty{-394}{kJ/mol}. Bước còn thiếu, carbon tới carbon monoxide, do đó phải là \qty{-111}{kJ/mol}.
:::

## Vì sao điều này quan trọng với sự sống

Định luật Hess là lí do đằng sau con chuột lang của Lavoisier. Một tế bào không đốt thức ăn của nó trong một bước nóng. Nó tháo một phân tử đường ra trong một chuỗi dài các phản ứng nhỏ, nhẹ nhàng, mỗi phản ứng toả ra một chút năng lượng mà tế bào có thể bắt lấy và tích trữ. Một ngọn lửa tháo cùng phân tử đường ấy ra trong một bước dữ dội. Hai đường đi khó mà trông khác nhau hơn. Vậy mà theo định luật Hess tổng biến thiên enthalpy là như nhau. Điểm xuất phát là một [[mole>]] glucose và sáu mol oxygen; điểm kết thúc là sáu mol carbon dioxide và sáu mol nước. Cả hai đường đều chung điểm xuất phát và điểm kết thúc ấy.

Tổng đó vào khoảng \qty{-2803}{kJ/mol} glucose, dù glucose cháy trong không khí hay được dùng trong cơ thể [@atkins2016]. @fig:f2-10-glucose-paths vẽ hai đường tới cùng một đích. Đây là lí do Atwater có thể đo giá trị nhiên liệu của một thức ăn bằng cách đốt nó, và tin rằng cơ thể nhận cùng năng lượng: nhiệt không phụ thuộc vào đường đi. Đó là lời biện minh lặng lẽ cho mỗi Calorie trên mỗi nhãn thực phẩm.

::: figure fig:f2-10-glucose-paths {fig=f2-10-glucose-paths width=0.9 alt="Một giản đồ năng lượng với hai mức. Mức cao bên trái là glucose cộng oxygen. Mức thấp bên phải là carbon dioxide cộng nước. Một đường là một mũi tên dài đi thẳng xuống, ghi nhãn cháy trong không khí, một bước dữ dội. Đường kia là một cầu thang gồm nhiều bước nhỏ đi xuống giữa cùng hai mức, ghi nhãn trong tế bào, nhiều bước nhỏ. Cả hai đường đều bắt đầu và kết thúc ở cùng các mức, và một dấu ngoặc bên phải đánh dấu cùng một biến thiên enthalpy, âm 2803 kilôjun trên mol, cho cả hai."}
Hai đường từ glucose tới carbon dioxide và nước. Một ngọn lửa đi một đoạn rơi dài; một tế bào đi nhiều bước nhỏ, bắt lấy năng lượng dọc đường. Cả hai đều bắt đầu và kết thúc ở cùng các mức, nên theo định luật Hess cả hai đều toả ra cùng một tổng, khoảng \qty{-2803}{kJ/mol}.
:::

::: evidence ev:f2-10-same-heat (Cơ thể toả ra lượng nhiệt mà thức ăn của nó toả ra khi bị đốt)
*Câu hỏi.* Một thức ăn có trao cho cơ thể cùng năng lượng mà nó trao khi bị đốt trong không khí không?

*Phương pháp.* Lavoisier và Laplace so sánh nhiệt của một con chuột lang sống với nhiệt của việc đốt than toả ra cùng lượng carbon dioxide [@lavoisier1789]. Một thế kỉ sau, Atwater đốt thức ăn trong một nhiệt lượng kế bom và, trong một nhiệt lượng kế hô hấp cỡ một căn phòng, đo lượng nhiệt mà một người sống bằng những thức ăn đó toả ra [@atwater1900].

*Đối chứng.* Nhiệt lượng kế đá được đọc khi không có con vật và không có lửa bên trong, để đo lượng đá tự tan.

*Kết quả.* Lượng nhiệt cơ thể toả ra khớp với lượng nhiệt của sự cháy, trong phạm vi sai số của phép đo.

*Loại trừ.* Nó loại trừ ý tưởng rằng một cơ thể sống tạo ra hay tiêu huỷ năng lượng, hoặc rằng trao đổi chất chậm cho một tổng khác với sự cháy nhanh.

*Còn bỏ ngỏ.* Nhiệt tự nó không hé lộ nhiều bước mà cơ thể đi giữa thức ăn và carbon dioxide cùng nước cuối cùng.
:::

Vậy biến thiên enthalpy cho bạn biết một phản ứng toả ra bao nhiêu nhiệt, bằng con đường ngắn nhất hay dài nhất đều như nhau. Nó không, tự mình, cho bạn biết liệu phản ứng có chạy hay không. Với điều đó bạn cần một ý tưởng thứ hai, entropy, và hai thứ hợp lại làm thành [[gibbs-free-energy>|năng lượng tự do Gibbs]] của Chương 11, thứ quyết định chiều của một phản ứng. Enthalpy là năng lượng; chương sau hỏi năng lượng ấy đẩy về phía nào.

::: check chk:f2-10-state-function
Enthalpy là một hàm trạng thái. Hãy giải thích điều này nghĩa là gì, và vì sao đó là lí do định luật Hess hoạt động.
:::

::: check chk:f2-10-hess-add
Phản ứng A cho \qty{-286}{kJ/mol} và phản ứng B cho \qty{-242}{kJ/mol}. Nếu một phản ứng C là A rồi tới B chạy ngược, thì biến thiên enthalpy của C là bao nhiêu?
:::

::: check chk:f2-10-glucose-path
Cháy glucose trong một ngọn lửa và dùng nó trong cơ thể cho cùng một biến thiên enthalpy. Định luật nào cho bạn biết điều này, và đặc điểm nào của các trạng thái đầu và cuối là lí do?
:::
