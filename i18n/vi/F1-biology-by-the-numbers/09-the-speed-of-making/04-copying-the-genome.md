---
title: Sao chép hệ gene
source: content/F1-biology-by-the-numbers/09-the-speed-of-making/04-copying-the-genome.md
source_hash: 288687af
translator: agent:f1-ch09
reviewed_by: ""
---

Hệ gene của *E. coli* là một vòng đơn DNA sợi kép, dài 4,639,221 cặp base [@blattner1997]. Hãy làm tròn thành 4,6 triệu. Trước khi một tế bào phân chia, nó phải chép cả vòng này, sao cho mỗi tế bào con nhận một bộ đầy đủ. Giờ bạn có một tốc độ và một chiều dài, nên bạn có thể bấm giờ công việc. Đây là phép tính đã mở đầu chương, và là phép tính không khớp cho tới khi bạn để tế bào làm một điều khôn khéo.

Hãy bắt đầu với một cỗ máy chép, một chạc, chạy từ một điểm trên vòng và chép dần vòng quanh. Ở chạc, sợi mới lớn thêm ở khoảng 1000 nucleotide mỗi giây trong một tế bào nhanh.

::: estimate est:f1-09-one-fork (Một chạc mất bao lâu để chép hệ gene *E. coli*?)
Vòng dài $N_\mathrm{g} = \qty{4.6e6}{nt}$ dọc một sợi [@blattner1997]. Một chạc chép nó ở khoảng $v = \qty{1000}{nt/s}$ [@cooper1968]. Thời gian để một chạc đi hết cả vòng là chiều dài chia cho tốc độ:
$$ t_1 = \frac{N_\mathrm{g}}{v} = \frac{\qty{4.6e6}{nt}}{\qty{1000}{nt/s}} = \qty{4600}{s}. $$
Đó là khoảng 77 phút. Ngay cả ở đầu chậm của sinh trưởng, nơi tế bào phân chia mỗi vài giờ, cái này dài hơn bạn có thể đoán, và trong một tế bào nhanh phân chia mỗi 20 phút nó dài quá xa. Một chạc đơn không thể theo kịp.
:::

Vậy tế bào không dùng một chạc. Khi một tế bào bắt đầu chép vòng của nó, nó mở DNA tại một điểm cố định duy nhất, điểm khởi đầu, và gửi ra hai chạc theo hai hướng ngược nhau. Hai chạc chép hai nửa của vòng cùng lúc và gặp nhau ở phía bên kia. Mỗi chạc chỉ có một nửa vòng để phủ, nên thời gian giảm một nửa.

::: estimate est:f1-09-two-forks (Hai chạc từ một điểm khởi đầu mất bao lâu?)
Hai chạc chia nhau vòng, nên mỗi chạc chép một nửa của nó, $N_\mathrm{g}/2$, ở cùng tốc độ $v = \qty{1000}{nt/s}$. Thời gian là
$$ t_2 = \frac{N_\mathrm{g}}{2v} = \frac{\qty{4.6e6}{nt}}{2 \times \qty{1000}{nt/s}} = \qty{2300}{s}. $$
Đó là khoảng 38 phút, gần với 40 phút mà Cooper và Helmstetter đo được cho một vòng chép đầy đủ ở *E. coli* [@cooper1968]. Hai chạc từ một điểm khởi đầu, ở tốc độ chạc đo được, cho thời gian chép đo được. Ước lượng và thí nghiệm khớp nhau.
:::

Hai chạc đưa thời gian chép xuống khoảng 40 phút, và đây là một con số cứng. Nó được định bởi chiều dài của vòng và tốc độ của chạc, và tế bào không dễ đổi cái nào. Chạc chạy nhanh gần bằng mức hoá học cho phép, và vòng dài như nó vốn dài. Vậy 40 phút là một sàn: một vòng chép, dù tế bào sắp xếp thế nào, cũng mất khoảng 40 phút. Đây là con số làm cho câu đố mở đầu trở nên sắc nét. Một tế bào trong môi trường giàu phân chia mỗi 20 phút, thế mà một bản chép đầy đủ DNA của nó mất 40. Làm sao mỗi tế bào con nhận được một vòng hoàn chỉnh?

Câu trả lời, mà Cooper và Helmstetter đã tìm ra, là tế bào bắt đầu một vòng chép mới trước khi vòng trước kết thúc. Hãy hình dung các chạc trên vòng trong @fig:f1-09-nested-forks. Một vòng chép bắt đầu ở điểm khởi đầu và chạy trong 40 phút. Nhưng chỉ sau 20 phút, khi tế bào phân chia, một vòng mới bắt đầu ở điểm khởi đầu của mỗi vòng đã chép được một nửa, ngay cả khi vòng đầu vẫn đang chạy trên phần ngoài. Ở bất kỳ khoảnh khắc nào, vòng mang các chạc từ hơn một vòng cùng lúc, lồng vào nhau. Tế bào luôn luôn đang chép, và nó bắt đầu một bản chép mới mỗi 20 phút dù mỗi bản chép mất 40 để hoàn thành.

::: figure fig:f1-09-nested-forks {fig=f1-09-nested-forks width=0.75 alt="Ba vòng tròn xếp một hàng, mỗi vòng là vòng DNA của E. coli, cho thấy các vòng chép chồng lên nhau. Vòng tròn bên trái có một cặp chạc vừa bắt đầu ở điểm khởi đầu trên đỉnh, và giữa chúng phần DNA đã chép được vẽ thành hai mạch cạnh nhau. Vòng tròn ở giữa, hai mươi phút sau, có cặp chạc đầu đó đi nửa đường vòng, và một cặp chạc mới vừa bắt đầu ở mỗi trong hai điểm khởi đầu mới, một trên mỗi bản chép, nên vòng giờ mang các chạc từ hai vòng lồng vào nhau. Vòng tròn bên phải cho thấy vòng đầu gặp nhau ở đáy khi một vòng thứ hai tiếp tục. Các mũi tên đánh dấu hướng mỗi chạc đi. Bức tranh cho thấy một tế bào bắt đầu một vòng chép mới trước khi vòng cuối kết thúc."}
Các vòng chép chồng lên nhau trên vòng *E. coli*. Mỗi vòng mất khoảng 40 phút, nhưng một vòng mới bắt đầu ở điểm khởi đầu mỗi thời gian phân chia, ở đây 20 phút, nên vòng mang các chạc lồng vào nhau từ hơn một vòng cùng lúc. Đây là cách một tế bào phân chia nhanh hơn mức nó có thể chép DNA của nó từ đầu tới cuối. Theo Cooper và Helmstetter [@cooper1968].
:::

Đây là một bài học sâu về các tốc độ và các sàn, và nó vươn xa ngoài vi khuẩn. Một tốc độ đặt một sàn dưới một thời gian: bạn không thể chép vòng nhanh hơn mức chạc cho phép. Nhưng một sàn dưới một vòng không phải là một sàn dưới thời gian phân chia, bởi tế bào có thể cho các vòng chồng lên nhau. Nó trả giá cho mẹo này bằng cách mang hơn một bản chép của vùng gần điểm khởi đầu, nên một tế bào nhanh giữ nhiều DNA hơn một tế bào chậm dù hệ gene là như nhau. Tế bào không thể thắng tốc độ của chạc, nên nó thắng đồng hồ theo một cách khác: nó không bao giờ ngừng chép. Mục sau đưa cùng ý tưởng này tới cả tế bào, nơi cái sàn do các ribosome đặt ra.

::: check chk:f1-09-one-vs-two
Một chạc cần khoảng 77 phút để chép vòng *E. coli*. Vì sao hai chạc chỉ cần khoảng 40, chứ không phải, chẳng hạn, cùng 77 hay một phần tư của nó?
:::

::: check chk:f1-09-overlap
Một vòng chép mất khoảng 40 phút, thế mà tế bào phân chia mỗi 20. Trong một hay hai câu, hãy nói tế bào trao cho mỗi tế bào con một vòng đầy đủ bằng cách nào bất chấp điều này.
:::
