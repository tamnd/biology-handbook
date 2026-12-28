---
title: Mỗi cặp theo cách riêng của nó
source: content/C1-cell-biology/14-halving-the-set/05-every-pair-on-its-own.md
source_hash: 6e8642b4
translator: agent:vi-c1-14
reviewed_by: ""
---

Trao đổi chéo trộn DNA bên trong một cặp. Một sự trộn thứ hai làm việc giữa các cặp. Hãy trở lại bước 2 của @mech:meiosis, nơi 23 cặp xếp hàng ngang qua giữa tế bào. Mỗi cặp có một nhiễm sắc thể tương đồng của mẹ và một của cha. Khi một cặp xếp hàng, thành viên nào cũng có thể quay về đầu nào của tế bào, và mỗi cặp định đoạt điều này theo cách riêng của nó, không đoái hoài tới các cặp khác. Đây là **phân li độc lập**. @fig:independent-assortment cho thấy nó với hai cặp.

::: figure fig:independent-assortment {fig=c1-14-independent-assortment width=0.8 alt="Hai cặp nhiễm sắc thể ở giữa một tế bào, một cặp dài và một cặp ngắn, các bản của mẹ ở một sắc độ và của cha ở một sắc độ khác. Hai cách bố trí được vẽ. Trong cách thứ nhất, cả hai nhiễm sắc thể của mẹ quay về phía trên. Trong cách thứ hai, cái dài của mẹ và cái ngắn của cha quay về phía trên. Các mũi tên cho thấy mỗi cách bố trí gửi một hỗn hợp khác nhau về mỗi đầu."}
Hai cặp có thể xếp hàng theo hai cách. Mỗi cách gửi một hỗn hợp khác nhau của các nhiễm sắc thể của mẹ và của cha về mỗi đầu. Với 23 cặp thì số cách lớn hơn nhiều. Không theo tỷ lệ.
:::

Với hai cặp chỉ có vài cách để xếp hàng, nhưng tế bào người có 23 cặp. Mỗi cặp là một có hoặc không, một đồng xu được tung riêng: thành viên của mẹ về phía trên, hoặc của cha. Số hỗn hợp khác nhau là hai nhân với chính nó 23 lần.

::: example ex:count-combinations (Bao nhiêu loại giao tử từ riêng sự xếp hàng)
Một tế bào người có 23 cặp nhiễm sắc thể [@tjio1956]. Mỗi cặp xếp hàng theo một trong hai cách, một cách riêng. Vậy số hỗn hợp khác nhau của các nhiễm sắc thể nguyên vẹn mà một tế bào có thể gửi vào một giao tử là
$$ 2^{23} = \qty{8388608}{}. $$
Đó là hơn tám triệu loại giao tử từ riêng sự xếp hàng, trước bất kỳ trao đổi chéo nào. Hai cha mẹ cùng nhau cho
$$ 2^{23} \times 2^{23} = 2^{46} \approx \qty{7.0e13}{} $$
hỗn hợp khác nhau của các nhiễm sắc thể nguyên vẹn trong một đứa con, khoảng 70 nghìn tỉ. Và điều này vẫn bỏ qua trao đổi chéo, thứ cắt và nối bên trong mỗi nhiễm sắc thể và làm con số thật lớn hơn nữa rất nhiều.
:::

Vậy hai sự trộn làm việc cùng một lúc. Trao đổi chéo, từ @sec:crossing-over, làm mỗi nhiễm sắc thể đơn thành một mảnh chắp vá mới của hai cha mẹ của nó. Phân li độc lập rồi chia các nhiễm sắc thể chắp vá này vào các giao tử theo hàng triệu cách. Cùng nhau chúng là vì sao một tinh trùng hoặc một trứng gần như không bao giờ giống bất kỳ cái nào được tạo trước nó, và vì sao hai đứa con của cùng cha mẹ, không phải sinh đôi cùng trứng, không bao giờ giống nhau. @fig:combinations đặt hai sự trộn cạnh nhau.

::: figure fig:combinations {fig=c1-14-combinations width=0.7 alt="Hai ô. Ô trái, phân li độc lập, cho thấy ba cặp cho tám cột kết quả như một cây nhỏ. Ô phải, trao đổi chéo, cho thấy một nhiễm sắc thể bị cắt và nối lại tại hai điểm thành nhiều kiểu. Một dấu nhân đứng giữa chúng, và một dòng bên dưới nói rằng hai cái cùng nhau cho nhiều hơn hẳn mỗi cái riêng."}
Hai nguồn của các hỗn hợp mới. Phân li độc lập chọn các nhiễm sắc thể nguyên vẹn; trao đổi chéo cắt bên trong chúng. Các tác động của chúng nhân lên nhau.
:::

::: principle prin:every-gamete-differs (Mỗi giao tử là một hỗn hợp mới) {scope="meiosis in humans and other animals with pairs of chromosomes" evidence=ev:crossover-counts}
Hai bước của giảm phân trộn các nhiễm sắc thể của cha mẹ. Phân li độc lập gửi thành viên nào cũng được của mỗi cặp vào một giao tử, theo cách riêng, cho $2^n$ hỗn hợp với $n$ cặp. Trao đổi chéo đổi các mảnh bên trong mỗi cặp. Cùng nhau chúng làm gần như mọi giao tử thành một tổ hợp mới, nên các con của cùng cha mẹ khác nhau.
:::

::: check chk:count-two-pairs
Một con vật hư cấu chỉ có 2 cặp nhiễm sắc thể. Từ riêng phân li độc lập, nó có thể tạo ra bao nhiêu loại giao tử? Hãy vẽ các cách xếp hàng để kiểm tra số đếm của bạn.
:::

::: check chk:why-siblings-differ
Anh em hoặc chị em của bạn, nếu bạn có, không phải là bản sao của bạn. Hãy gọi tên hai bước của giảm phân làm cho điều này như vậy, và nói trong một dòng mỗi bước trộn cái gì.
:::
