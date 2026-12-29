---
title: Láng giềng xuyên qua chuỗi
source: content/M1-proteins-and-enzymes/05-folds-and-partners/02-neighbours-across-the-chain.md
source_hash: "edaf779c"
translator: agent:m1-ch05
reviewed_by: ""
---

Hãy cầm một sợi dây giày và thả nó xuống bàn. Một số chỗ của sợi dây chạm vào những chỗ khác, và các chỗ chạm nhau ấy thường cách xa nhau khi bạn kéo thẳng sợi dây. Thả lại lần nữa, và những chỗ khác chạm nhau. Protein khác sợi dây ở một điểm. Mỗi phân tử myoglobin gấp lại với gần như cùng những chỗ chạm nhau.

Vì thế một danh sách các chỗ chạm nhau mô tả được một nếp gấp. Bạn có thể ghi nó ra mà không cần hình vẽ nào, và máy tính có thể so sánh hai danh sách như thế. Mục này làm một danh sách.

## Bản đồ ai chạm vào ai

Hãy vẽ một hình vuông. Đánh số các gốc từ 1 đến 153 dọc cạnh dưới, rồi một lần nữa dọc cạnh trái. Đặt một chấm ở nơi gốc số $i$ trên trục này và gốc số $j$ trên trục kia nằm gần nhau trong nếp gấp. Một hình như thế gọi là bản đồ tiếp xúc. Bạn cần một quy tắc cho chữ "gần". Quy tắc thường dùng là hai carbon alpha cách nhau dưới \qty{0.8}{nm} và cách nhau ít nhất bốn chỗ trên chuỗi. @fig:m1-05-contact-map cho thấy kết quả với myoglobin.

::: figure fig:m1-05-contact-map {fig=m1-05-contact-map width=1 alt="Bên trái: một bản đồ hình vuông có số của gốc từ 1 đến 153 trên cả hai trục. Các chấm nằm dọc đường chéo ở chỗ các đoạn xoắn, và trong vài vệt ngắn xa đường chéo. Ba vệt được ghi tên: B và E, A và H, F và H. Bên phải: hai thanh bắt chéo nhau, một thanh ghi B và một thanh ghi E, với sáu cặp chấm nối bằng nét đứt ở chỗ chúng bắt chéo."}
(a) Bản đồ tiếp xúc của myoglobin. Một chấm nghĩa là hai carbon alpha cách nhau dưới \qty{0.8}{nm} và cách nhau ít nhất bốn chỗ trên chuỗi. Các chữ ở dưới là các đoạn xoắn. (b) Ở chỗ hai đoạn xoắn bắt chéo nhau, một mảng gốc của đoạn này chạm vào một mảng gốc của đoạn kia. Bản đồ được tính từ mục 1MBN [@watson1969], còn hình (b) là hình vẽ.
:::

Hãy đọc bản đồ từ đường chéo ra ngoài. Gần đường chéo là những cặp láng giềng trên chuỗi. Một đoạn xoắn tạo nên một dải dày ở đó, vì mỗi gốc ở gần gốc thứ tư đứng sau nó. Xa đường chéo là những cặp làm nên nếp gấp. Mảng ở chỗ 25 trên trục này và 60 trên trục kia nói rằng xoắn B nằm tựa vào xoắn E. Mảng ở chỗ 10 và 130 nói rằng đoạn xoắn đầu tiên chạm vào đoạn cuối cùng.

Có 262 chấm trong một nửa bản đồ. Với 99 chấm trong số đó, hai gốc cách nhau từ 20 chỗ trở lên. Trong 28 cặp đoạn xoắn có thể có, 15 cặp chạm nhau và 13 cặp thì không. Đó là câu trả lời cho một câu hỏi mà hình vẽ phân tử còn để mơ hồ: phần nào giữ phần nào.

## Điều gì giữ các láng giềng

Bốn loại lực tác động ở nơi hai phần của chuỗi gặp nhau. Bạn đã biết tất cả từ Tập F2.

1. *Mặt kị nước áp vào mặt kị nước.* Leucine, valine, phenylalanine và những amino acid giống chúng nằm ở nơi các thanh gặp nhau, tránh xa nước. [[hydrophobic-effect|Hiệu ứng kị nước]] đẩy chúng lại với nhau.
2. *Hình khớp với hình.* Gờ của đoạn xoắn này nằm trong rãnh của đoạn xoắn kia. Sự khít ấy cho nhiều lực hút yếu cùng một lúc.
3. *Liên kết hydrogen.* Các nhóm phân cực bị cách khỏi nước tìm được bạn ghép ở bên trong. Một nhóm bị vùi mà không có bạn ghép thì tốn năng lượng, nên người ta ít thấy nhóm như vậy. [[hydrogen-bond|Liên kết hydrogen]] được trình bày ở Tập F2.
4. *Điện tích cạnh điện tích.* Một lysine gần một glutamate có thể hút nhau ở bề mặt. Ở bên trong, điện tích hiếm gặp. Trong 46 protein một chuỗi, 4% diện tích bị giấu bên trong là diện tích mang điện, so với 19% diện tích bên ngoài [@miller1987].

Ở một số protein có thêm loại thứ năm, một liên kết cộng hoá trị giữa hai nguyên tử sulfur. Myoglobin không có liên kết nào như thế. Chương 6, Trình tự nắm giữ nếp gấp, cộng tất cả các lực này lại. Chương ấy cho thấy tổng của chúng nhỏ đến bất ngờ.

::: lab lab:m1-05-who-touches-whom (Ai chạm vào ai trong myoglobin) {kind=data data=fold-coordinates alt="Một bảng có các cột số của gốc, tên gốc, đoạn xoắn, x, y và z, và bên cạnh là một tờ giấy có bản đồ hình vuông với vài chấm đã vẽ."}
Bạn cần một bảng tính và tệp `myoglobin.csv` của bộ dữ liệu `fold-coordinates`. Tệp có một hàng cho mỗi gốc trong số 153 gốc: số, tên, chữ của đoạn xoắn, và vị trí của carbon alpha tính bằng nanômét. Các vị trí ấy là số đo được, lấy từ mục 1MBN [@watson1969].

Khoảng cách giữa hai điểm có toạ độ $(x_1, y_1, z_1)$ và $(x_2, y_2, z_2)$ là $\sqrt{(x_1 - x_2)^2 + (y_1 - y_2)^2 + (z_1 - z_2)^2}$.

1. *Thử công thức của bạn.* Hãy tính khoảng cách giữa gốc 1 và gốc 2, rồi giữa 2 và 3, và cứ thế xuống hết bảng. Mỗi giá trị phải gần \qty{0.38}{nm}. Nếu có giá trị nào không như vậy, trước hết hãy tìm lỗi trong công thức.
2. *Hai đầu.* Gốc 1 và gốc 153 cách nhau bao xa? Hãy so với sợi chỉ dài \qty{57.8}{nm}.
3. *Tiên đoán của bạn.* Gốc 64 và gốc 93 cách nhau bao xa?
4. *Láng giềng của một gốc.* Hãy tính khoảng cách từ gốc 131 tới mọi gốc khác. Bao nhiêu gốc ở gần hơn \qty{1}{nm}? Hãy làm như thế với gốc 121. Trong hai gốc, gốc nào nằm gần giữa phân tử, và gốc nào ở một góc?
5. *Hai đoạn xoắn.* Hãy lập một bảng với các gốc của xoắn B dọc cạnh bên và các gốc của xoắn E dọc cạnh trên. Điền các khoảng cách và đánh dấu mỗi khoảng cách dưới \qty{0.8}{nm}. Bạn được bao nhiêu dấu, và chúng nằm trong một mảng hay rải khắp bảng? Cặp nào gần nhau nhất, và đó là những amino acid nào?

Hãy ghi mỗi con số cùng đơn vị của nó. Sau đó làm câu tự kiểm bên dưới.
:::

::: check chk:m1-05-lab-numbers
Hãy viết năm câu trả lời của bạn từ @lab:m1-05-who-touches-whom vào một danh sách, mỗi câu có đơn vị. Câu nào sẽ thay đổi nếu ở bước 5 bạn chọn \qty{1}{nm} làm giới hạn cho một chỗ tiếp xúc? Sau đó hãy so danh sách với các câu trả lời.
:::

::: check chk:m1-05-read-the-map
Trên bản đồ tiếp xúc của một protein khác, bạn thấy một dải dày dọc đường chéo từ gốc 5 đến 20 và một dải từ 30 đến 45. Một mảng nằm ở 8 trên trục này và 42 trên trục kia, và một mảng thứ hai ở 17 và 33. Hãy mô tả nếp gấp trong một câu. Hai đoạn xoắn chạy cùng chiều hay ngược chiều?
:::

::: check chk:m1-05-lace-and-protein
Vì sao một bản đồ tiếp xúc làm từ một phân tử myoglobin lại khớp với phân tử tiếp theo, còn bản đồ làm từ một sợi dây giày thì không khớp với lần thả tiếp theo?
:::
