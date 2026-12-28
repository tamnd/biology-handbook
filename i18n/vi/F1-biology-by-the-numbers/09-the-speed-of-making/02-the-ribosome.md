---
title: Ribosome
source: content/F1-biology-by-the-numbers/09-the-speed-of-making/02-the-ribosome.md
source_hash: 21c89aec
translator: agent:f1-ch09
reviewed_by: ""
---

Ribosome là nhà máy protein của tế bào. Nó nắm lấy một sợi RNA thông tin, đọc ba chữ một lần, và với mỗi bộ ba nó thêm một amino acid vào protein đang lớn. Mỗi chu kỳ đọc và thêm mất một thời gian ngắn, gần như cố định. Câu hỏi là ngắn tới mức nào, bởi điều đó định một protein mất bao lâu để dựng.

Tốc độ này đã được đo nhiều lần ở *E. coli*, và câu trả lời là gần 20 amino acid mỗi giây trong một tế bào sinh trưởng nhanh ở nhiệt độ cơ thể [@bremer1996]. Giá trị chính xác trôi theo tốc độ sinh trưởng, từ khoảng 12 amino acid mỗi giây trong một tế bào sinh trưởng chậm tới khoảng 20 trong một tế bào nhanh, bởi một tế bào sinh trưởng nhanh chạy các ribosome của nó căng hơn. Hãy lấy 20 amino acid mỗi giây làm mốc cho một tế bào nhanh, và nhớ nó đi kèm một sinh vật và một điều kiện, như mọi con số tốt đều vậy.

::: evidence ev:f1-09-ribosome-rate (Một ribosome dựng một protein nhanh thế nào?)
*Câu hỏi.* Một ribosome thêm bao nhiêu amino acid vào một protein đang lớn mỗi giây trong một tế bào *E. coli* sống?

*Phương pháp.* Bremer và Dennis gom các phép đo *E. coli* đang lớn: tổng protein làm ra trong một thời gian đã biết, số ribosome đang làm việc, và tỉ lệ số ribosome đó đang hoạt động. Họ chia số amino acid nối mỗi giây cho số ribosome đang làm việc để có tốc độ cho một ribosome, ở vài tốc độ sinh trưởng [@bremer1996].

*Đối chứng.* Tốc độ được tìm ở một dải tốc độ sinh trưởng đặt bởi độ giàu của môi trường, nên xu hướng theo tốc độ sinh trưởng, chứ không phải một điều kiện đơn lẻ, ủng hộ giá trị này.

*Kết quả.* Một ribosome thêm khoảng 12 tới 21 amino acid mỗi giây, tăng theo tốc độ sinh trưởng. Trong một tế bào sinh trưởng nhanh, tốc độ gần 20 amino acid mỗi giây, ở \qty{37}{°C}.

*Loại trừ.* Nó loại trừ ý tưởng rằng một ribosome chạy ở một tốc độ cố định cho mọi tế bào. Tốc độ được định bởi trạng thái của tế bào, không phải bởi riêng ribosome.

*Còn bỏ ngỏ.* Con số là một trung bình trên mọi protein một tế bào làm ra. Một ribosome đơn trên một thông điệp đơn có thể dừng lại ở một chỗ khó, nên tốc độ tức thời thay đổi quanh trung bình.
:::

Giờ hãy đưa tốc độ vào việc. Một protein vi khuẩn điển hình là một chuỗi khoảng 300 amino acid [@milo2015]. Ở 20 amino acid mỗi giây, nó mất bao lâu để dựng?

::: estimate est:f1-09-translate (Dựng một protein mất bao lâu?)
Một ribosome thêm amino acid ở tốc độ $k = \qty{20}{aa/s}$ trong một tế bào sinh trưởng nhanh [@bremer1996]. Một protein điển hình dài $N = \qty{300}{aa}$ [@milo2015]. Thời gian để dựng nó là chiều dài chia cho tốc độ, từ @eq:f1-09-build-time:
$$ t = \frac{N}{k} = \frac{\qty{300}{aa}}{\qty{20}{aa/s}} = \qty{15}{s}. $$
Vậy một ribosome hoàn thành một protein tầm trung trong khoảng 15 giây. Tốc độ tốt tới khoảng một chữ số, và protein chạy từ dưới 100 tới trên 1000 amino acid, nên hãy đọc đáp số là vài giây tới một phút, với 15 giây cho trường hợp điển hình. Ngay cả protein đơn dài nhất, một chuỗi vài nghìn amino acid, cũng được dựng trong vài phút.
:::

Điều này trả lời dự đoán thứ nhất của bạn. Một protein không được dựng trong tức khắc, cũng không mất hàng phút. Nó mất hàng giây: khoảng 15 cho một protein điển hình. @fig:f1-09-ribosome-timeline vẽ chiếc đồng hồ. Con số này đáng giữ, bởi nó định nhịp của nhiều việc một tế bào làm. Khi một tế bào gặp một điều kiện mới và phải làm một protein mới để đáp lại nó, cái chờ là hàng giây, không ít hơn và hiếm khi nhiều hơn.

::: figure fig:f1-09-ribosome-timeline {fig=f1-09-ribosome-timeline width=0.8 alt="Một thanh thời gian nằm ngang từ không tới hai mươi giây, đánh dấu mỗi năm giây. Một ribosome ngồi bên trái và một chuỗi protein đang lớn trải dọc thanh khi thời gian trôi, đạt tới chiều dài đầy đủ ba trăm amino acid ở mốc mười lăm giây, được tô đậm. Mỗi hạt của chuỗi là một giây làm việc. Một mốc khác cho thấy một protein ngắn một trăm amino acid xong ở năm giây, và một ghi chú bên phải nói rằng một protein dài sáu trăm mất khoảng ba mươi giây, quá đầu thanh. Bức tranh cho thấy một protein điển hình được dựng trong khoảng mười lăm giây."}
Dựng một protein, vẽ theo một chiếc đồng hồ. Ở 20 amino acid mỗi giây, một protein 300 amino acid hoàn thành ở khoảng 15 giây. Một protein ngắn hoàn thành sớm hơn, một protein dài muộn hơn, tất cả trong khoảng vài giây tới một phút. Thời gian từ @est:f1-09-translate.
:::

Sẽ có ích khi đặt thời gian này bên cạnh một thời gian khác mà tế bào biết rõ. Một protein nhỏ băng qua bề rộng của một tế bào *E. coli* bằng một bước đi ngẫu nhiên trong một phần nhỏ của giây, ít hơn nhiều so với 15 giây dùng để dựng nó (thời gian để lang thang một quãng đường là chủ đề của [[diffusion-time>]], gặp ở một chương sau và trong Quyển C1). Vậy một protein hoàn thành đến được chỗ của nó trong tế bào nhanh hơn nhiều so với lúc nó được làm ra. Dựng, chứ không phải di chuyển, là bước chậm cho một protein đơn. Điều đó sẽ quan trọng khi chương đếm một tế bào phải dựng bao nhiêu.

::: check chk:f1-09-protein-time
Một ribosome dựng ở khoảng 20 amino acid mỗi giây. Hãy cho thấy một protein 300 amino acid mất khoảng 15 giây, và nói một protein 1200 amino acid sẽ mất bao lâu.
:::

::: check chk:f1-09-rate-varies
Một tế bào sinh trưởng chậm dựng protein ở khoảng 12 amino acid mỗi giây, một tế bào nhanh ở khoảng 20. Vì sao cùng một ribosome chạy ở các tốc độ khác nhau trong hai tế bào, và tốc độ nào nên đi vào sổ tay của bạn cùng con số?
:::
