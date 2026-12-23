---
title: Định luật tốc độ
source: content/F2-chemistry-for-biology/12-rates/02-the-rate-law.md
source_hash: 08dce08e
translator: agent:f2-ch12
reviewed_by: ""
---

Trong phòng lab tại nhà của @sec:how-fast-a-reaction-goes bạn đã pha loãng peroxide và tốc độ đầu rơi xuống. Đó là manh mối đầu tiên dẫn tới một quy luật chung: tốc độ của một phản ứng phụ thuộc vào lượng chất phản ứng có mặt. Cho vào nhiều thì phản ứng chạy nhanh hơn; cho vào ít thì nó chạy chậm hơn. Điều này hợp lý theo bức tranh về một phản ứng như một đám hạt phải gặp nhau: chúng càng chen chúc thì càng hay gặp nhau. Cách chính xác mà tốc độ phụ thuộc vào các lượng gọi là định luật tốc độ của phản ứng.

Một [[rate-law>]] là một phương trình cho tốc độ từ các nồng độ của các chất phản ứng. Với một phản ứng có một chất phản ứng A, nó có dạng
$$ \text{rate} = k\,[\mathrm{A}]^n. $$
Hai thứ trong phương trình này là mới, và mỗi thứ có một nghĩa giản dị. Số $k$ ở phía trước là hằng số tốc độ, và luỹ thừa $n$ là bậc của phản ứng. Hãy xét từng thứ một.

::: definition def:f2-12-rate-constant (Hằng số tốc độ) {lean="none: a term of chemistry, not a statement of mathematics"}
**Hằng số tốc độ** $k$ là con số trong định luật tốc độ định ra tốc độ của một phản ứng. Nó là tốc độ mà phản ứng sẽ có nếu mọi nồng độ trong định luật tốc độ đều bằng \qty{1}{mol/L}. Một $k$ lớn nghĩa là một phản ứng nhanh và một $k$ nhỏ là một phản ứng chậm. Hằng số tốc độ không đổi khi bạn đổi các nồng độ, nhưng nó đổi theo nhiệt độ, và một chất xúc tác làm nó đổi. Đơn vị của nó phụ thuộc vào bậc, sao cho tốc độ luôn ra theo mol/(L s).
:::

::: definition def:f2-12-reaction-order (Bậc của một phản ứng) {lean="none: a term of chemistry, not a statement of mathematics"}
**Bậc phản ứng** theo một chất phản ứng là luỹ thừa mà nồng độ của chất phản ứng ấy được nâng lên trong định luật tốc độ. Nếu $\text{rate} = k\,[\mathrm{A}]^n$, phản ứng là bậc $n$ theo A. Bậc được tìm bằng thực nghiệm, không đọc ra từ phương trình cân bằng. Nó thường là 0, 1 hay 2, và nó cho bạn biết tốc độ đáp lại một thay đổi của nồng độ ấy mạnh đến đâu.
:::

Bậc là phần hữu ích, vì nó cho bạn biết ngay việc nhân đôi một chất phản ứng làm gì với tốc độ. @fig:f2-12-rate-vs-conc vẽ ba trường hợp thường gặp.

::: figure fig:f2-12-rate-vs-conc {fig=f2-12-rate-vs-conc width=0.85 alt="Một đồ thị tốc độ phản ứng theo chiều lên của trang so với nồng độ của một chất phản ứng theo chiều ngang của trang. Ba đường khởi đầu ở vùng gốc toạ độ. Một đường nằm ngang bằng phẳng được ghi là bậc không, tốc độ không đổi. Một đường thẳng dốc qua gốc toạ độ được ghi là bậc một, tốc độ nhân đôi khi nồng độ nhân đôi. Một đường cong uốn lên trên được ghi là bậc hai, tốc độ tăng gấp bốn khi nồng độ nhân đôi. Hai đường dẫn chấm chấm cho thấy ở gấp đôi nồng độ thì tốc độ bậc một cao gấp đôi và tốc độ bậc hai cao gấp bốn."}
Tốc độ đáp lại nồng độ thế nào, cho ba bậc thường gặp. Bậc không: tốc độ không phụ thuộc vào nồng độ, nên đường thẳng nằm ngang. Bậc một: tốc độ tỉ lệ với nồng độ, nên một đường thẳng qua gốc toạ độ, và nhân đôi nồng độ thì nhân đôi tốc độ. Bậc hai: tốc độ đi theo bình phương, nên nhân đôi nồng độ cho bốn lần tốc độ.
:::

## Đọc bậc từ các con số

Bạn tìm bậc bằng cách đổi một nồng độ và theo dõi tốc độ làm gì. Đây đúng là điều mà phòng lab peroxide pha loãng làm. Đổi nồng độ theo một thừa số đã biết, đo tốc độ ban đầu mỗi lần, và so sánh.

::: example ex:f2-12-find-order (Bậc của phản ứng peroxide)
Trong phòng lab của @sec:how-fast-a-reaction-goes một người đọc đã đo tốc độ ban đầu của bọt ở ba độ pha loãng của peroxide, giữ men như nhau mỗi lần. Viết dưới dạng nồng độ peroxide tương đối so với tốc độ đầu tương đối:

| Peroxide, tương đối | Tốc độ ban đầu, tương đối |
| --- | --- |
| 1 | 1,00 |
| 1/2 | 0,52 |
| 1/4 | 0,26 |

Giảm peroxide đi một nửa thì tốc độ giảm gần một nửa; giảm đi một phần tư thì tốc độ rơi xuống còn khoảng một phần tư. Tốc độ đi theo nồng độ theo tỉ lệ thuận, nên phản ứng là bậc một theo peroxide: $\text{rate} = k\,[\mathrm{H_2O_2}]$. Điều này khớp với động học đã công bố của catalase trên peroxide loãng [@flowers2019].
:::

Một phản ứng bậc một là trường hợp thường gặp nhất và hữu ích nhất, và phần còn lại của chương dựa vào nó. Trong một phản ứng bậc một tốc độ là hằng số tốc độ nhân nồng độ,
$$ \text{rate} = k\,[\mathrm{A}], $$
nên tốc độ là một phần cố định của cái còn lại. Khi nồng độ cao thì phản ứng nhanh; khi nồng độ rơi thì phản ứng chậm lại theo bước. Tỉ lệ đều đặn ấy có một hệ quả gọn gàng, là mục kế tiếp: thời gian để dùng hết một nửa cái đang có luôn như nhau.

::: check chk:f2-12-double
Một phản ứng là bậc hai theo chất phản ứng duy nhất của nó, $\text{rate} = k\,[\mathrm{A}]^2$. Bạn nhân đôi nồng độ của A. Tốc độ đổi theo thừa số nào?
:::

::: check chk:f2-12-k-temperature
Một học sinh nói: "Tôi đã thêm chất phản ứng, nên hằng số tốc độ $k$ đã tăng lên." Hãy sửa lại cho học sinh trong một câu, dùng định nghĩa của hằng số tốc độ.
:::

::: check chk:f2-12-order-from-data
Khi nồng độ của một chất phản ứng bị cắt xuống một phần ba, tốc độ ban đầu cũng rơi xuống một phần ba. Bậc của phản ứng theo chất phản ứng ấy là bao nhiêu?
:::
