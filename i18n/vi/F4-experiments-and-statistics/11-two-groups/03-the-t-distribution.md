---
title: Phân phối t
source: content/F4-experiments-and-statistics/11-two-groups/03-the-t-distribution.md
source_hash: 9ec777ee
translator: agent:f4-ch11
reviewed_by: ""
---

Bạn có một t. Để nói tình cờ đạt tới một giá trị lớn như thế bao lâu một lần, bạn đối chiếu nó với đường cong mà t đi theo khi hai nhóm đến từ cùng một nguồn. Nếu bạn biết độ trải thật của các phép đo, đường cong đó sẽ là chuông chuẩn: khoảng cách giữa hai trung bình, chia cho nhiễu thật của nó, tản ra theo hình chuông quen thuộc. Nhưng bạn không biết độ trải thật. Bạn ước lượng nó từ chính cái mẫu nhỏ, và bản thân ước lượng thì thiếu chắc chắn. Sự thiếu chắc chắn thêm đó làm rộng đường cong.

Đây là vì sao sự làm rộng xảy ra. Nhiễu ở phần dưới của t được dựng từ các độ trải mẫu $s_1$ và $s_2$, và một mẫu nhỏ cho một ước lượng độ trải chập chờn. Thỉnh thoảng một mẫu nhỏ tình cờ rơi chặt, nên $s$ của nó ra quá nhỏ, nhiễu ra quá nhỏ, và t ra quá lớn, mà chẳng cần hiệu ứng thật nào giúp. Chuông chuẩn không cho phép điều này, vì nó giả định nhiễu ở phần dưới là một con số cố định, đã biết. Đường cong thật phải gánh rủi ro rằng phần dưới bị ước lượng thấp, và rủi ro đó hiện ra dưới dạng đuôi dày hơn: các giá trị t lớn xuất hiện thường hơn mức chuông chuẩn nói. Đường cong gánh rủi ro này là phân phối t.

@fig:f4-11-t-vs-normal cho thấy đường cong t trên nền chuông chuẩn. Đường cong t nằm hơi thấp hơn ở giữa và vươn hơi cao hơn ở đuôi. Khoảng cách rộng khi mẫu nhỏ và hẹp lại khi mẫu lớn lên, cho tới khi với một mẫu lớn đường cong t và chuông chuẩn nằm gần như chồng lên nhau. Cỡ của khoảng cách do một con số định đoạt, bậc tự do.

::: figure fig:f4-11-t-vs-normal {fig=f4-11-t-vs-normal width=0.9 alt="Ba đường cong hình chuông vẽ trên cùng một trục, tâm tại không, với trục ngang ghi t từ khoảng âm bốn đến bốn. Một đường cong đậm nét liền là chuông chuẩn, cao nhất ở giữa và có đuôi mảnh nhất. Một đường cong nét đứt cho hai bậc tự do nằm thấp hơn hẳn ở giữa và có đuôi dày nhất, vươn cao hơn hẳn đường cong chuẩn ở ngoài gần cộng và trừ ba. Một đường cong chấm chấm cho tám bậc tự do nằm giữa hai cái, gần chuẩn ở giữa nhưng vẫn dày hơn một chút ở đuôi. Một mũi tên ghi đuôi dày hơn chỉ vào đường cong cho hai bậc tự do ở gần ba, nơi nó nằm cao hơn hẳn đường cong chuẩn. Một bảng chú giải ở góc trên bên trái nêu tên ba đường."}
Đường cong t trên nền chuông chuẩn. Với hai bậc tự do đường cong t thấp hơn nhiều ở giữa và dày hơn nhiều ở đuôi. Với tám nó gần chuẩn nhưng vẫn nặng hơn ở đuôi. Khi bậc tự do lớn lên đường cong t dâng lên gặp chuẩn. Đuôi dày hơn là vì sao một mẫu nhỏ cần một t lớn hơn để đạt cùng mức bất ngờ.
:::

::: definition def:f4-11-degrees-of-freedom (Bậc tự do)
Bậc tự do đếm xem dữ liệu cho bao nhiêu mẩu thông tin độc lập để ước lượng độ trải, sau khi các trung bình đã được tính. Mỗi trung bình bạn ấn định dùng mất một mẩu, vì một khi trung bình và tất cả trừ một trong các giá trị đã biết, giá trị cuối cũng bị ấn định theo. Một nhóm đơn gồm $n$ phép đo có $n - 1$ bậc tự do cho độ trải của nó. Hai nhóm, mỗi nhóm nhường một bậc cho trung bình riêng, có

$$ n_1 + n_2 - 2 $$

bậc tự do khi các độ trải được gộp. Bậc tự do càng nhiều, ước lượng độ trải càng chắc, và đường cong t càng nằm gần chuông chuẩn.
:::

Bậc tự do là lượng dữ liệu đứng sau nhiễu, và đường cong t là cả một họ đường cong, mỗi giá trị của bậc tự do một đường. Với ít bậc tự do ước lượng độ trải chập chờn, đuôi dày, và một t lớn không bất ngờ như vẻ của nó. Với nhiều bậc, ước lượng độ trải vững, đuôi mảnh, và đường cong là chuông chuẩn gần như hoàn toàn. Đây là lý do hình thức khiến các mẫu nhỏ đòi phải thận trọng: cùng một t mang ý nghĩa ít hơn khi nó tựa trên ít dữ liệu hơn.

Dạng Welch, cái giữ hai độ trải tách rời, không dùng số đếm mộc ở trên. Vì nó trộn hai ước lượng độ trải có thể khác cỡ, nó dùng một số bậc tự do được chỉnh nằm giữa bậc tự do của nhóm nhỏ hơn và tổng gộp, tính ra từ cách hai độ trải và cỡ kết hợp. Bạn sẽ không mấy khi tính nó bằng tay; một bảng hay một chương trình cho ra nó. Quy tắc đáng mang theo là cái số đếm mộc đã cho thấy: bậc tự do được chỉnh nhỏ hơn khi hai nhóm trải khác nhau quá, và bậc tự do nhỏ hơn có nghĩa đuôi dày hơn và một phép kiểm định cứng hơn. Khi hai nhóm khớp nhau về độ trải và cỡ, số được chỉnh trở về số đếm gộp ở trên.

::: check chk:f4-11-why-fatter
Một người bạn lập luận rằng đường cong cho t phải là chuông chuẩn mộc, vì trung bình của nhiều phép đo có hình chuông. Vì sao đường cong t dày hơn ở đuôi so với chuông chuẩn khi mẫu nhỏ?
:::
