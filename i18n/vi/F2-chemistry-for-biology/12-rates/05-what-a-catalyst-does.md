---
title: Chất xúc tác làm gì
source: content/F2-chemistry-for-biology/12-rates/05-what-a-catalyst-does.md
source_hash: d49c5a17
translator: agent:f2-ch12
reviewed_by: ""
---

Rào của @sec:the-energy-barrier là cố định với một phản ứng cho trước, nên dường như chỉ có hai cách tăng tốc một phản ứng: thêm chất phản ứng, hoặc làm ấm nó. Nhưng có một cách thứ ba, và đó là cách mà một tế bào dùng. Bạn có thể hạ thấp chính cái rào. Một chất làm điều này, mà không bị dùng hết, là một chất xúc tác.

::: definition def:f2-12-catalyst (Chất xúc tác) {lean="none: a term of chemistry, not a statement of mathematics"}
Một **chất xúc tác** là một chất tăng tốc một phản ứng mà không bị phản ứng dùng hết. Nó hoạt động bằng cách cho phản ứng một đường mới với năng lượng hoạt hoá thấp hơn. Vì nó không bị dùng hết, một lượng nhỏ chất xúc tác có thể giúp một lượng lớn chất phản ứng phản ứng, lặp đi lặp lại. Một chất xúc tác có mặt ở cuối phản ứng với cùng lượng như lúc đầu.
:::

Một chất xúc tác không đẩy phản ứng mạnh hơn. Nó mở một lối dễ hơn vòng qua rào. Phản ứng không xúc tác phải trèo trọn cái rào của @fig:f2-12-energy-barrier. Chất xúc tác liên kết các chất phản ứng, giữ chúng trong một sắp xếp có ích và chào một tuyến khác tới các sản phẩm, một tuyến có điểm cao nhất thấp hơn. @fig:f2-12-catalyst-path vẽ cả hai tuyến trên một sơ đồ.

::: figure fig:f2-12-catalyst-path {fig=f2-12-catalyst-path width=0.95 alt="Một sơ đồ đường năng lượng với hai tuyến từ cùng các chất phản ứng ở bên trái tới cùng các sản phẩm ở bên phải. Tuyến trên là một ngọn đồi cao đơn độc, được ghi là không có chất xúc tác, với một mũi tên đi lên cao cho năng lượng hoạt hoá lớn của nó. Tuyến dưới là một ngọn đồi nhỏ hơn, được ghi là có chất xúc tác, với một mũi tên đi lên ngắn cho năng lượng hoạt hoá nhỏ của nó; nó được vẽ thành một bướu đôi thoai thoải để gợi ý rằng chất xúc tác giữ các chất phản ứng ở giữa đường. Cả hai tuyến khởi đầu ở cùng mức chất phản ứng và kết thúc ở cùng mức sản phẩm, và một ghi chú đánh dấu rằng điểm đầu và điểm cuối, và do đó biến thiên enthalpy, là như nhau cho cả hai."}
Cùng một phản ứng có và không có chất xúc tác. Cả hai tuyến bắt đầu ở cùng các chất phản ứng và kết thúc ở cùng các sản phẩm, nên biến thiên enthalpy là như nhau theo cách nào cũng vậy. Chất xúc tác không đổi chỗ phản ứng bắt đầu hay kết thúc. Nó chỉ hạ thấp cái rào ở giữa, từ ngọn đồi cao xuống ngọn đồi thấp, để nhiều va chạm hơn hẳn có đủ năng lượng. Phản ứng chạy nhanh hơn, nhưng tới cùng đích.
:::

Ba điều theo sau từ sơ đồ, và mỗi điều đều đáng chú ý.

Thứ nhất, một chất xúc tác đổi tốc độ, không đổi chiều. Các chất phản ứng và sản phẩm nằm ở cùng độ cao có hay không có nó, nên biến thiên enthalpy không đổi, và một chất xúc tác không thể làm một phản ứng vốn không đi được đi. Nó chỉ tăng tốc một phản ứng vốn đã đi xuống về năng lượng tự do.

Thứ hai, một chất xúc tác tăng tốc phản ứng thuận và phản ứng nghịch theo cùng một thừa số, vì nó hạ thấp cái rào duy nhất mà cả hai phải vượt. Nên nó không dịch chuyển thế cân bằng của một phản ứng có thể đi cả hai chiều. Nó chỉ đưa hệ tới thế cân bằng ấy sớm hơn. Bản thân thế cân bằng, [[chemical-equilibrium>]], là chủ đề của chương kế tiếp.

Thứ ba, vì rào nằm trong một số mũ âm trong phương trình Arrhenius, ngay cả một mức hạ thấp vừa phải cũng cho một sự tăng tốc lớn. @est:f2-12-catalyst-speedup tính ra là lớn đến đâu.

::: estimate est:f2-12-catalyst-speedup (Một rào thấp hơn giúp được bao nhiêu)
Một chất xúc tác hạ thấp năng lượng hoạt hoá của một phản ứng đi \qty{30}{kJ/mol} ở nhiệt độ cơ thể, $T = \qty{310}{K}$. Theo phương trình Arrhenius hằng số tốc độ đổi theo thừa số
$$ e^{\Delta E_\mathrm{a}/(RT)} = e^{30000/(8.314 \times 310)} \approx e^{11.6} \approx 1 \times 10^{5}. $$
Vậy hạ rào đi \qty{30}{kJ/mol}, chưa tới một nửa độ bền của một liên kết đơn, tăng tốc phản ứng lên khoảng một trăm nghìn lần [@flowers2019]. Đây là vì sao một mức sụt nhỏ của rào lại đáng giá đến thế, và vì sao các vật sống đầu tư nhiều đến vậy vào các chất xúc tác.
:::

Chất xúc tác có mặt ở khắp nơi trong công nghiệp và trong đời sống hằng ngày. Một lớp mỏng platinum và các kim loại khác trong ống xả của một chiếc xe, bộ chuyển đổi xúc tác, biến các khí độc thành các khí an toàn hơn khi chúng lướt qua, và ra khỏi không đổi. Sắt xúc tác phản ứng cố định nitrogen từ không khí thành phân bón. Các kim loại không xuất hiện trong phương trình cân bằng, vì chúng được thu lại ở cuối. Nhưng những chất xúc tác tinh xảo nhất trong tất cả không phải là kim loại. Chúng là các enzyme mà một tế bào dựng nên từ protein, và chúng là mục kế tiếp.

::: check chk:f2-12-not-used-up
Một nhúm chất xúc tác giúp nhiều kilôgam chất phản ứng phản ứng. Sao mà ít thế lại làm được nhiều thế? Trả lời trong một câu.
:::

::: check chk:f2-12-same-ends
Một chất xúc tác có đổi biến thiên enthalpy $\Delta H$ của một phản ứng không? Dùng @fig:f2-12-catalyst-path để nói vì sao có hoặc vì sao không.
:::

::: check chk:f2-12-direction
Một phản ứng đi lên về năng lượng tự do và không đi. Một người bạn nói: "Thêm một chất xúc tác thì nó sẽ đi." Người bạn đúng không? Nói vì sao.
:::
