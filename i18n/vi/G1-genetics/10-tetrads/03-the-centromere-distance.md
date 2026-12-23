---
title: Khoảng cách đến tâm động
source: content/G1-genetics/10-tetrads/03-the-centromere-distance.md
source_hash: d11854c9
translator: agent:g1-c1-10
reviewed_by: ""
---

Một trao đổi chéo giữa một gene và tâm động của nó là cái biến phân li ở lần phân bào thứ nhất thành [[second-division-segregation]]. Gene càng nằm xa tâm động của nó, càng có nhiều chỗ cho một trao đổi chéo như thế, và do đó một lần giảm phân càng thường cho thấy dạng phân li lần thứ hai. Đây đúng là lôgic đo khoảng cách giữa hai gene từ mức độ thường xuyên chúng tái tổ hợp, điều mà Chương 8 phát triển thành [[linkage-mapping>|lập bản đồ liên kết]]. Ở đây một trong hai điểm không phải là gene thứ hai mà là chính tâm động, và nang có trật tự cho ta đếm các trao đổi chéo một cách trực tiếp.

Hãy đếm một số lớn nang từ phép lai và phân mỗi nang thành phân li lần thứ nhất hay phân li lần thứ hai theo hàng bào tử của nó. Gọi phần cho thấy phân li lần thứ hai là tần suất phân li lần thứ hai. Một phỏng đoán ngây thơ sẽ đặt khoảng cách bằng tần suất đó, nhưng như thế gấp đôi giá trị thật, và lý do đáng được nhìn thấy.

Hãy nhìn lại một nang phân li lần thứ hai. Một trao đổi chéo đơn chỉ dính tới hai trong bốn nhiễm sắc tử có mặt lúc đó. Hai nhiễm sắc tử kia không bị động tới, và các bào tử chúng cho ra thuộc loại bố mẹ, tức loại phân li lần thứ nhất. Nên trong mỗi nang phân li lần thứ hai chỉ một nửa trong bốn sản phẩm là tái tổ hợp cho khoảng từ gene tới tâm động. Một trao đổi chéo là một sự kiện tính trên mỗi nhiễm sắc tử, nhưng nang được chấm điểm nguyên cả. Để khôi phục tần suất trao đổi chéo trên mỗi nhiễm sắc tử, cái mà một khoảng cách bản đồ đếm, phải chia đôi tần suất phân li lần thứ hai.

::: principle prin:g1-10-centromere-distance (Khoảng cách đến tâm động) {scope="a single gene scored in ordered asci, as in Neurospora, where first-division and second-division segregation can be told apart" evidence=ev:g1-10-ordered-reading}
Khoảng cách từ một gene tới tâm động của nó, tính bằng [[map-unit>|đơn vị bản đồ]], là

$$ d = \frac{1}{2} \times \frac{\text{number of second-division asci}}{\text{total asci}} \times 100. $$

Hệ số một nửa có ở đó vì chỉ hai trong bốn nhiễm sắc tử của một nang phân li lần thứ hai là tái tổ hợp cho khoảng từ gene tới tâm động. Một đơn vị bản đồ là một phần trăm sản phẩm tái tổ hợp. Dạng phân li lần thứ hai đòi hỏi một trao đổi chéo giữa gene và tâm động (@sec:reading-an-ordered-ascus, @ev:g1-10-ordered-reading), nên tần suất của nó bám theo khoảng cách của gene tới tâm động, đúng như các số đếm của Lindegren cho thấy [@lindegren1933; @griffiths2020].
:::

::: definition def:g1-10-centromere-distance (Khoảng cách đến tâm động)
**Khoảng cách đến tâm động** của một gene là khoảng cách bản đồ giữa gene và [[centromere>]] của nó, tìm từ các nang có trật tự bằng một nửa tần suất [[second-division-segregation]], tính bằng [[map-unit>|đơn vị bản đồ]]. Nó đo mức độ thường xuyên một trao đổi chéo rơi vào giữa gene và tâm động của nó, và do đó đặt gene so với tâm động trên một bản đồ nhiễm sắc thể.
:::

Phép tính thì ngắn một khi các nang đã được đếm. Ví dụ minh hoạ dưới đây dùng các số tròn chọn để cho thấy các bước; các số đếm không phải từ một phép lai thật.

::: example ex:g1-10-compute-distance (Tính một khoảng cách đến tâm động)
Giả sử 100 nang được chấm điểm cho gene bào tử tối và phân theo hàng bào tử của chúng. 70 nang cho thấy khối bốn-và-bốn của phân li lần thứ nhất, và 30 nang cho thấy một dạng cài vào nhau, phân li lần thứ hai. Tần suất phân li lần thứ hai là $30/100 = 0.30$.

Chia đôi nó, vì chỉ hai trong bốn bào tử của mỗi nang phân li lần thứ hai là tái tổ hợp cho khoảng từ gene tới tâm động: $0.30 / 2 = 0.15$. Dưới dạng phần trăm thì đây là 15, nên gene nằm cách tâm động của nó 15 đơn vị bản đồ.

Viết thành một dòng, $d = \tfrac{1}{2} \times \tfrac{30}{100} \times 100 = 15$ đơn vị bản đồ. @fig:g1-10-centromere-distance đặt số đếm và phép tính ra cạnh nhau.
:::

::: figure fig:g1-10-centromere-distance {fig=g1-10-centromere-distance width=1 alt="Ở trên, một thanh gồm 100 nang chia thành hai phần: một phần rộng gồm 70 ghi là phân li ở lần phân bào thứ nhất, bốn và bốn, và một phần hẹp hơn gồm 30 ghi là phân li ở lần phân bào thứ hai, cài vào nhau. Dưới thanh, một dòng số học đọc: khoảng cách bằng một nửa nhân ba mươi trên một trăm nhân một trăm, bằng 15 đơn vị bản đồ. Một ghi chú nhỏ nêu rằng các số đếm là một ví dụ minh hoạ, không phải số liệu từ một phép lai thật."}
Một ví dụ minh hoạ về khoảng cách đến tâm động. Trong 100 nang được chấm điểm, 30 nang cho thấy phân li lần thứ hai. Một nửa của phần đó, biểu diễn dưới dạng phần trăm, cho ra 15 đơn vị bản đồ từ gene tới tâm động. Các số đếm ở đây được chọn để cho thấy các bước và không phải từ một phép lai thật.
:::

Khoảng cách đến tâm động đặt một gene so với một mốc cố định trên nhiễm sắc thể của nó, là tâm động, chỉ dùng các phép lai một gene. Đó là một phép đo mà các nang có trật tự làm cho khả thi và một đám đông bào tử tản mát không thể cho, vì đám đông không thể phân biệt một sản phẩm phân li lần thứ nhất với một sản phẩm phân li lần thứ hai. Nang nấm men không có trật tự, nên việc đọc riêng này mất đi; nhưng như mục tiếp theo cho thấy, một cách phân loại khác của bốn sản phẩm vẫn đo được liên kết và khoảng cách giữa hai gene.

::: check chk:g1-10-why-half
Trong công thức khoảng cách đến tâm động, vì sao tần suất phân li lần thứ hai được nhân với một nửa? Hãy tham chiếu tới việc một trao đổi chéo đơn dính tới bao nhiêu trong bốn nhiễm sắc tử.
:::

::: check chk:g1-10-compute
Trong một phép lai chấm điểm ở *Neurospora*, 120 nang cho thấy phân li lần thứ nhất và 80 nang cho thấy phân li lần thứ hai cho một gene. Gene cách tâm động của nó bao xa, tính bằng đơn vị bản đồ?
:::
