---
title: Đếm số loài
source: content/L1-ecology/13-diversity/01-count-the-kinds.md
source_hash: "8bf1b9d3"
translator: agent:l1-ch13
reviewed_by: ""
---

Hai cái ao nằm cạnh nhau gần ngôi làng của Chương 1. Đây là một ví dụ với những con số đặt ra. Trong mỗi ao bạn thấy 100 cây có rễ, thuộc bốn loài. Trong ao trong có 25 cây mỗi loài. Trong ao kia 97 cây là cỏ nến, còn ba cây cuối là một cây súng, một cây cói và một cây rau bợ. Ao nào đa dạng hơn?

Nếu bạn đếm số loài thì hai ao bằng nhau: bốn và bốn. Phép đếm này có một cái tên.

::: definition def:l1-13-species-richness (Độ giàu loài) {lean="none: a definition of life science; the formal content is the size of a finite set"}
**Độ giàu loài** $S$ của một nơi hay một mẫu là số loài có trong đó. Nó không có đơn vị. Hãy luôn nói rõ bạn đã đếm những sinh vật nào, trên diện tích nào, và đã xem bao nhiêu cá thể.
:::

Nhưng hãy đi dọc bờ ao và nhìn mười cây chọn bằng bốc thăm. Ở ao trong bạn gần như luôn thấy ba hoặc bốn loài. Ở ao kia bạn sẽ thấy mười cây cỏ nến trong khoảng 73 trên 100 lần thử. Số loài mà bạn thấy phụ thuộc vào việc các cá thể được chia đều đến đâu, và vào việc bạn nhìn bao nhiêu cây. Tập L2 có hai công cụ cho việc này. Một [[diversity-index>|chỉ số đa dạng]] gộp độ giàu loài và độ đồng đều vào một con số, còn [[rarefaction>|phép quy về cùng cỡ mẫu]] so sánh công bằng những mẫu có cỡ khác nhau.

Chương này dùng $S$, vì ai cũng có thể đếm số loài.

## Một nửa khu rừng là mười lăm loài

Hãy trở lại hòn đảo, nơi có tên là Barro Colorado. Năm 1982, ô rừng có 21 457 cây dày hơn 10 cm, thuộc 225 loài [@condit2002]. Nếu mỗi loài có phần như nhau thì mỗi loài sẽ có khoảng 95 cây. @fig:l1-13-common-rare cho thấy các phần thật.

::: figure fig:l1-13-common-rare {fig=l1-13-common-rare width=1 alt="Một đồ thị với 225 cột mảnh, mỗi loài một cột, xếp từ loài phổ biến nhất đến loài hiếm nhất. Số cây đi từ 0 đến 1 800. Hai cột đầu lên đến khoảng 1 700, rồi các cột tụt nhanh. 15 cột đầu màu đỏ sẫm, kèm chữ 15 loài, một nửa số cây. 210 cột còn lại màu xám và chẳng mấy chốc quá thấp để nhìn thấy, kèm chữ 210 loài, nửa còn lại."}
225 loài cây dày hơn 10 cm trong ô rừng ở Barro Colorado năm 1982, mỗi loài một cột. Các cột là số đếm từ dữ liệu mở của cuộc điều tra [@condit2002].
:::

Loài cây phổ biến nhất, *Faramea occidentalis*, có 1 717 thân, còn *Trichilia tuberculata* có 1 681. Mười lăm loài giữ một nửa số cây. Ở đầu kia, 66 loài có ít hơn mười cây mỗi loài, và 19 loài có một cây. Loài đứng giữa danh sách có 25 cây, tức khoảng một cây trên mỗi hai hecta.

::: example ex:l1-13-mean-and-middle (Trung bình và điểm giữa)
Số cây trung bình của mỗi loài là $21457 / 225 = 95.4$. Trung vị là 25. Một trung bình nằm cao như vậy so với trung vị nói rằng vài con số lớn đã kéo nó lên. Mười lăm loài phổ biến nhất có tất cả 10 781 cây, và $10781 / 21457 = 0.502$, tức một nửa.

Một trường hợp giới hạn để kiểm tra: nếu mọi loài phổ biến như nhau thì trung bình và trung vị là cùng một con số.
:::

Quy luật này không phải là chuyện lạ của một hòn đảo. Hãy lấy bất kì danh sách nào gồm nhiều loài kèm số đếm, từ bướm đêm quanh ngọn đèn đến chim trong thị trấn. Gần như lần nào bạn cũng thấy vài loài phổ biến và một cái đuôi dài gồm những loài hiếm.

Vậy câu hỏi của chương này có một dạng sắc hơn. Không khó để thấy mười lăm loài cây phổ biến lấp đầy một khu rừng ra sao. Điều khó hiểu là cái đuôi dài. Một loài có mười cây trên 50 hecta có thể mất hết chúng trong vài trận bão. Vì sao vẫn còn nhiều loài như thế?

## Sổ thu chi của các loài

Chương 6, Những con số tăng lên, đã lập sổ cho một quần thể với bốn cánh cửa. Chúng ta cũng có thể lập một cuốn sổ cho các loài:

$$ \text{số loài sau} = \text{số loài bây giờ} + \text{số loài đến} - \text{số loài mất đi} $$ {#eq:l1-13-ledger}

Một loài đến khi cây mầm đầu tiên của nó mọc lên từ một hạt được gió đưa hay được mang từ bên ngoài vào. Qua những thời gian dài, loài mới còn đến vì loài cũ tách thành những loài mới, như Tập E1 giải thích. Một loài mất khỏi ô rừng khi cây cuối cùng của nó ở đó chết. Nó vẫn có thể sống ngay bên cạnh, nên đây là mất khỏi ô rừng chứ không phải mất khỏi Trái Đất.

Mỗi lời giải thích trong chương này phải tác động qua một trong hai cánh cửa ấy. Khi ai đó nói cho bạn biết vì sao một nơi giàu loài, hãy hỏi họ đang nói đến cánh cửa nào.

::: check chk:l1-13-two-ponds
Một người bạn lấy mẫu mười cây ở mỗi ao trong ví dụ rồi báo lại: "Ao trong có bốn loài và ao xanh có một loài. Ao trong giàu gấp bốn lần." Điều gì đúng trong lời báo này, và điều gì sai?
:::

::: check chk:l1-13-which-count
Cùng một ô rừng có 225 loài trong mục này và 299 loài ở phần mở đầu chương. Hãy nêu lí do.
:::
