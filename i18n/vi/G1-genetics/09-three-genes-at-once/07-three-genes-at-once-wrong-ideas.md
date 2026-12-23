---
title: Những ý sai cần để ý
source: content/G1-genetics/09-three-genes-at-once/07-three-genes-at-once-wrong-ideas.md
source_hash: c33ab614
translator: agent:g1-c1-09
reviewed_by: ""
---

Mỗi ý dưới đây đều phổ biến, và mỗi ý có một hạt hợp lý trong đó. Hãy nói trước cái gì sai, rồi đọc tiếp.

::: misconception mis:g1-09-r-is-distance (Tần số tái tổ hợp chính là khoảng cách bản đồ)
Với các gene gần thì hai cái gần như như nhau, nên dễ luôn xem chúng là một thứ. Chúng tách ra khi các gene đi xa nhau. Tần số tái tổ hợp chỉ đếm những đời con ra tái tổ hợp, và một trao đổi chéo thứ hai biến một thể tái tổ hợp trở lại thành bố mẹ, nên phép đếm bỏ sót các kép bị giấu. Tệ hơn, nó không bao giờ vượt quá một nửa, trong khi một khoảng cách thật không có trần. Một khoảng cách bản đồ được dựng từ các khoảng ngắn cộng lại, hoặc được thu lại từ một tần số lớn bằng một hàm bản đồ. @sec:map-functions chỉ ra khoảng chênh và cách khép nó.
:::

::: misconception mis:g1-09-order-from-names (Các chữ a, b, c đã cho sẵn thứ tự trên nhiễm sắc thể)
Các gene thường được đặt tên theo một danh sách, nên danh sách trông như một thứ tự. Không phải vậy. Các tên chỉ là nhãn, gắn vào các gene trước khi ai biết chúng nằm ở đâu. Trong phép lai đã làm các nhãn chạy $a$, $b$, $c$, nhưng thứ tự trên nhiễm sắc thể là $a$, $c$, $b$. Thứ tự đến từ các phép đếm, không phải từ các tên: tìm gene mà các trao đổi chéo kép dời đi, và gene đó nằm ở giữa. @sec:eight-classes-and-the-order tìm thứ tự từ dữ liệu.
:::

::: misconception mis:g1-09-middle-is-present (Gene giữa là gene lộ ra trong lớp hiếm nhất)
Các lớp hiếm nhất gọi tên gene giữa, nên có vẻ như gene giữa phải là gene bạn thấy trong chúng. Đó không phải quy tắc. Gene giữa là gene khác nhau giữa một lớp trao đổi chéo kép và một lớp bố mẹ, dù nó lộ ra hay bị giấu ở đó. Hãy đặt lớp hiếm nhất cạnh một lớp bố mẹ và tìm gene duy nhất đã lật; gene đó nằm ở giữa. @sec:eight-classes-and-the-order đặt hai lớp cạnh nhau.
:::

::: misconception mis:g1-09-doubles-dont-count (Các trao đổi chéo kép không tái tổ hợp cho gì và có thể bỏ qua)
Các lớp trao đổi chéo kép trông giống các lớp bố mẹ ở hai gene ngoài, nên dễ bị cám dỗ gạt chúng sang bên. Chúng là lớp giàu thông tin nhất trong tất cả. Chúng gọi tên gene giữa, chúng tái tổ hợp ở cả hai khoảng và vì thế tính vào cả hai khoảng cách, và số của chúng so với số chờ đợi cho sự nhiễu. Bỏ chúng ra thì cả hai khoảng cách ra quá ngắn và không thể tìm được sự nhiễu. @sec:the-two-map-distances và @sec:interference-and-coincidence đều dựa vào chúng.
:::

::: misconception mis:g1-09-interference-blocks-all (Sự nhiễu nghĩa là một trao đổi chéo thứ hai không thể xảy ra gần trao đổi chéo thứ nhất)
Từ "nhiễu" nghe có vẻ tuyệt đối, như thể một trao đổi chéo đóng cửa với một cái khác. Nó chỉ làm giảm cơ hội. Hệ số trùng hợp đo mức giảm đến đâu: $c = 1$ là không có nhiễu gì, $c = 0$ là chặn hoàn toàn, và các giá trị thật nằm giữa, như 0.6 trong phép lai đã làm. Một giá trị 0.6 nghĩa là 60 phần trăm số trao đổi chéo kép chờ đợi vẫn xuất hiện, không phải không có cái nào. @sec:interference-and-coincidence đặt con số giữa hai cực.
:::

::: misconception mis:g1-09-always-map-function (Bạn luôn phải đưa một tần số tái tổ hợp qua một hàm bản đồ)
Các hàm bản đồ sửa một vấn đề thật, nên có vẻ an toàn nhất là dùng một cái mỗi lần. Với các gene gần nó hầu như không thay đổi gì, vì $r$ và $d$ gần bằng nhau ở đó, và nó có thể thêm độ chính xác giả. Một hàm bản đồ đáng dùng chỉ khi một khoảng cách đủ lớn để các trao đổi chéo bội cắn, cỡ trên 0.15 trở lên. Hãy dựng từ các khoảng ngắn nơi bạn có thể, và chỉ với tới Haldane hoặc Kosambi cho những đoạn dài. @sec:map-functions nói khi nào mỗi cái đáng dùng.
:::
