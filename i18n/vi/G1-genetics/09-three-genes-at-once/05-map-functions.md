---
title: Các hàm bản đồ
source: content/G1-genetics/09-three-genes-at-once/05-map-functions.md
source_hash: 99b72b05
translator: agent:g1-c1-09
reviewed_by: ""
---

Một bản đồ dựng từ các khoảng ngắn thì cộng lại được, như phép lai đã làm cho thấy: 10 và 20 đơn vị bản đồ thành 30. Nhưng một tần số tái tổ hợp đo giữa hai gene xa nhau không theo kịp khoảng cách thật. Đoạn nhiễm sắc thể càng sâu, nó càng tụt lại, và nó không bao giờ vượt quá một nửa. Đây là lý do, và cách sửa cho đúng.

Một giao tử là tái tổ hợp đối với hai gene chỉ khi một số lẻ trao đổi chéo rơi vào giữa chúng: một trao đổi chéo đổi chỗ hai đầu, một cái thứ hai đổi chúng lại, một cái thứ ba đổi chúng lần nữa. Một số chẵn đưa về cách sắp xếp bố mẹ. Trên một đoạn ngắn, trao đổi chéo là hiếm, gần như mọi thể tái tổ hợp đến từ một trao đổi chéo đơn, và tần số tái tổ hợp tăng nhịp với khoảng cách. Trên một đoạn dài, hai, ba hoặc nhiều trao đổi chéo trở nên thường, số lẻ và số chẵn cân bằng về bằng nhau, và tần số tái tổ hợp phẳng ra ở một nửa. Đó là trần bạn đã gặp ở chương trước: 0.5 là tần số tái tổ hợp của các gene xa nhau đến mức số trao đổi chéo lẻ và chẵn là bằng khả năng, điều này cũng giống hệt như không liên kết chút nào.

Vậy tần số tái tổ hợp $r$ là một thước đo khoảng cách công bằng chỉ khi nó còn nhỏ. Để đọc một khoảng cách từ một $r$ lớn, bạn cần một công thức gỡ lại các trao đổi chéo bội bị giấu. Một công thức như thế là một hàm bản đồ.

::: definition def:map-function (Hàm bản đồ)
Một **hàm bản đồ** là một công thức biến một tần số tái tổ hợp $r$ thành một khoảng cách bản đồ $d$, hiệu chỉnh cho các trao đổi chéo bội mà một phép đếm đơn bỏ sót. Khoảng cách bản đồ được đo bằng morgan, trong đó một morgan là độ dài mà trên đó trung bình chờ đợi một trao đổi chéo, nên 0.30 morgan là 30 đơn vị bản đồ. Một hàm bản đồ tốt có $r \approx d$ với khoảng cách nhỏ và $r \to 0.5$ khi $d$ lớn lên, sao cho các gene xa cho một tần số tái tổ hợp bằng một nửa. Hai hàm dùng phổ biến là hàm của Haldane và của Kosambi.
:::

Hàm bản đồ đầu tiên, của J. B. S. Haldane năm 1919, xem các trao đổi chéo như rơi ngẫu nhiên và độc lập dọc theo nhiễm sắc thể, không có nhiễu gì cả [@haldane1919].

::: model mod:haldane-function (Hàm bản đồ Haldane) {lean="none: a model of crossovers as chance events, not a statement of mathematics"}
Các trao đổi chéo rơi độc lập dọc theo nhiễm sắc thể, với trung bình $2d$ cho một khoảng cách bản đồ $d$ tính bằng morgan, không có nhiễu. Khi đó tần số tái tổ hợp là
$$ r = \frac{1 - e^{-2d}}{2}, $$
và, xoay lại để cho khoảng cách từ tần số,
$$ d = -\tfrac{1}{2}\ln(1 - 2r). $$
Mô hình hỏng ở nơi các trao đổi chéo không độc lập, tức là bất cứ nơi nào sự nhiễu đang hoạt động.
:::

**Hàm Haldane** là tên của cặp công thức này. Nó có đúng hình dạng: với $d$ nhỏ nó cho $r \approx d$, và khi $d$ lớn lên $r$ leo về một nửa nhưng không bao giờ đạt. Nhược điểm của nó là giả thiết không có nhiễu. Vì các trao đổi chéo thật có nhiễu, hàm Haldane đặt các gene quá xa nhau trên các khoảng cách trung bình.

Năm 1944 D. D. Kosambi dựng một hàm bản đồ có tính đến sự nhiễu, để một trao đổi chéo nén các láng giềng của nó nhiều hơn khi chúng gần và ít hơn khi chúng xa [@kosambi1944].

::: model mod:kosambi-function (Hàm bản đồ Kosambi) {lean="none: a model of crossovers with distance-dependent interference, not a statement of mathematics"}
Sự nhiễu mạnh giữa các trao đổi chéo gần và mờ dần theo khoảng cách, theo cách đặc biệt làm cho hệ số trùng hợp bằng $2r$. Khi đó tần số tái tổ hợp là
$$ r = \frac{\tanh(2d)}{2}, $$
và, xoay lại,
$$ d = \tfrac{1}{4}\ln\!\left(\frac{1 + 2r}{1 - 2r}\right). $$
Mô hình hỏng ở nơi sự nhiễu không theo quy tắc này, nhưng trên các khoảng cách ngắn và trung bình nó khớp dữ liệu thật tốt.
:::

**Hàm Kosambi** là tên của cặp này. Như của Haldane nó cho $r \approx d$ với $d$ nhỏ và $r \to 0.5$ với $d$ lớn, nhưng giữa hai đầu nó nằm gần đường thẳng hơn, vì nó không giả thiết các trao đổi chéo độc lập. @fig:g1-09-map-functions đặt hai đường cong cạnh quan hệ thô $r = d$.

::: figure fig:g1-09-map-functions {fig=g1-09-map-functions width=1 alt="Một đồ thị với khoảng cách bản đồ d tính bằng morgan trên trục ngang, từ 0 đến 1, và tần số tái tổ hợp r trên trục đứng, từ 0 đến 0.5. Một đường ngang nét đứt đánh dấu trần ở r bằng 0.5. Ba đường cong khởi đầu cùng nhau ở gốc, nơi tất cả bằng d với khoảng cách ngắn. Đường thẳng nét đứt r bằng d tăng nhanh nhất và đạt trần ở d bằng 0.5. Đường cong Kosambi tăng nhanh thứ nhì và uốn qua, tiến đến 0.5 từ dưới. Đường cong Haldane tăng chậm nhất và ở thấp nhất, cũng tiến đến 0.5. Các nhãn ghi thô r bằng d, Kosambi, và Haldane."}
Tần số tái tổ hợp theo khoảng cách bản đồ. Đường thẳng nét đứt là cách đọc ngây thơ, rằng tần số bằng khoảng cách; nó chỉ đúng gần gốc. Cả hai hàm bản đồ uốn khỏi nó và phẳng về trần ở 0.5, vì các trao đổi chéo bội giấu mình bên trong phép đếm. Kosambi, vốn tính đến sự nhiễu, ở gần đường thẳng hơn Haldane, vốn không tính.
:::

Hãy làm phép hiệu chỉnh cho phép lai của ta. Hai gene ngoài $a$ và $b$ cho một tần số tái tổ hợp hai gene là 0.276. Đọc như một khoảng cách thô đó là 27.6 đơn vị bản đồ, thiếu so với 30 thật mà các khoảng ngắn cho. Đưa $r = 0.276$ qua Haldane:
$$ d = -\tfrac{1}{2}\ln(1 - 0.552) = -\tfrac{1}{2}\ln(0.448) = 0.40, $$
tức là 40 đơn vị bản đồ, vượt xa 30 thật, vì Haldane bỏ qua sự nhiễu vốn mạnh ở đây. Bây giờ qua Kosambi:
$$ d = \tfrac{1}{4}\ln\!\left(\frac{1.552}{0.448}\right) = \tfrac{1}{4}\ln(3.46) = 0.31, $$
tức là 31 đơn vị bản đồ, gần với 30 mà bản đồ khoảng cho. Với phép lai này, nơi sự nhiễu là thật, Kosambi là phép hiệu chỉnh tốt hơn. Đó là điều thường thấy: Haldane là mô hình đơn giản hơn, Kosambi là mô hình khớp hơn trên các khoảng cách mà một phép lai duy nhất có thể với tới.

Một hàm bản đồ quan trọng nhất khi các gene quá xa nhau để đo bằng những bước ngắn. Với các gene gần thì $r$ và $d$ gần bằng nhau và hàm nào cũng để con số gần như không đổi. Nghề là dựng một bản đồ từ các khoảng ngắn nơi bạn có thể, như phép lai ba điểm cho phép, và chỉ với tới một hàm bản đồ khi một khoảng cách đủ lớn để các trao đổi chéo bị giấu cắn.

::: check chk:g1-09-why-half
Vì sao một tần số tái tổ hợp không bao giờ vượt quá một nửa, dù hai gene nằm xa nhau đến đâu? Hãy dùng ý tưởng về số lẻ và số chẵn trao đổi chéo trong câu trả lời của bạn.
:::

::: check chk:g1-09-which-function
Một phép lai hai gene cho một tần số tái tổ hợp 0.30. Bạn biết rằng sự nhiễu ở sinh vật này mạnh trên một khoảng cách như thế. Bạn sẽ tin hàm bản đồ nào hơn cho khoảng cách bản đồ, và vì sao?
:::
