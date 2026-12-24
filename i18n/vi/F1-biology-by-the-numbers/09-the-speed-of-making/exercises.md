---
title: Bài tập
source: content/F1-biology-by-the-numbers/09-the-speed-of-making/exercises.md
source_hash: 7207113e
translator: agent:f1-ch09
reviewed_by: ""
---

Một sao nghĩa là một bài ngắn, và ba sao nghĩa là một dự án nhỏ. Hãy cho mọi tốc độ, chiều dài và thời gian kèm đơn vị của nó, và hỏi với mỗi đáp số: nó là giây, phút hay giờ, và nó có nằm dưới cái sàn mà các cỗ máy cho phép không?

::: exercise exr:f1-09-build-time {level=1 kind=computation}
Một cỗ máy thêm đơn phân vào một chuỗi đang lớn ở tốc độ $k$, vào một chuỗi dài $N$.

1. Hãy viết thời gian $t$ để dựng chuỗi theo $N$ và $k$.
2. Một ribosome thêm \qty{20}{aa/s}. Nó mất bao lâu để dựng một protein gồm \qty{400}{aa}?
3. Một RNA polymerase thêm \qty{60}{nt/s}. Bao lâu qua một thông điệp gồm \qty{1200}{nt}?
:::

::: exercise exr:f1-09-true-false {level=1 kind=context}
Với mỗi phát biểu, hãy nói nó đúng hay sai, và sửa các phát biểu sai trong một dòng.

1. Một protein lớn hơn được dựng nhanh hơn một protein nhỏ.
2. DNA polymerase là cỗ nhanh nhất trong ba cỗ máy chế tạo.
3. Một tế bào làm một protein ngay khoảnh khắc nó cần.
4. Để dựng protein nhanh hơn, một tế bào chạy nhiều ribosome hơn cùng lúc.
:::

::: exercise exr:f1-09-order {level=1 kind=context}
Ba cỗ máy chế tạo của *E. coli* chạy ở khoảng \qty{20}{aa/s}, \qty{60}{nt/s} và \qty{1000}{nt/s}.

1. Hãy gọi tên mỗi cỗ máy và khớp nó với tốc độ của nó.
2. Hãy xếp chúng theo thứ tự tốc độ, chậm nhất trước.
3. Cỗ nhanh nhất nhanh hơn cỗ chậm nhất khoảng hệ số bao nhiêu?
:::

::: exercise exr:f1-09-protein-time {level=1 kind=computation}
Một ribosome dựng ở \qty{20}{aa/s}.

1. Nó mất bao lâu qua một protein ngắn gồm \qty{100}{aa}?
2. Bao lâu qua một protein dài gồm \qty{1000}{aa}?
3. Hãy cho thời gian cho một protein điển hình \qty{300}{aa}, và nói ba đáp số trải theo giây, phút hay giờ.
:::

::: exercise exr:f1-09-rate-with-growth {level=1 kind=context}
Một ribosome chạy ở khoảng \qty{12}{aa/s} trong một *E. coli* sinh trưởng chậm và khoảng \qty{20}{aa/s} trong một tế bào nhanh.

1. Cùng một ribosome có chạy ở một tốc độ cố định trong mọi tế bào không?
2. Trong một dòng, hãy nói vì sao một tế bào sinh trưởng nhanh chạy các ribosome của nó căng hơn.
3. Tốc độ nào, và điều kiện nào, nên đi vào sổ tay của bạn cùng con số?
:::

::: exercise exr:f1-09-one-fork {level=2 kind=computation}
Vòng *E. coli* dài khoảng \qty{4.6e6}{nt} dọc một sợi, và một chạc chép nó ở khoảng \qty{1000}{nt/s}.

1. Một chạc mất bao lâu để chép cả vòng, tính bằng giây và bằng phút?
2. Một tế bào nhanh phân chia mỗi \qty{20}{min}. Một chạc có theo kịp không? Hãy trả lời có hay không.
:::

::: exercise exr:f1-09-two-forks {level=2 kind=computation}
Tế bào mở vòng của nó tại một điểm khởi đầu và gửi ra hai chạc theo hai hướng ngược nhau, mỗi chạc ở \qty{1000}{nt/s}.

1. Mỗi chạc chép bao nhiêu phần của vòng?
2. Một vòng chép đầy đủ giờ là bao lâu, tính bằng phút?
3. Hãy so sánh đáp số của bạn với \qty{40}{min} mà Cooper và Helmstetter đo được.
:::

::: exercise exr:f1-09-overlap {level=2 kind=context}
Một vòng chép vòng *E. coli* mất khoảng \qty{40}{min}, thế mà một tế bào nhanh phân chia mỗi \qty{20}{min}.

1. Nếu một tế bào phải hoàn thành một bản chép trước khi bắt đầu bản kế tiếp, thời gian phân chia ngắn nhất sẽ là bao nhiêu?
2. Thay vào đó tế bào làm gì, để mỗi tế bào con vẫn nhận một vòng đầy đủ?
3. Tế bào trả gì cho mẹo này, xét về một tế bào nhanh giữ bao nhiêu DNA?
:::

::: exercise exr:f1-09-transcribe-translate {level=2 kind=computation}
Một gene gồm \qty{900}{nt} được chép thành một thông điệp ở \qty{60}{nt/s}, và protein \qty{300}{aa} mà nó mã hoá sau đó được dựng ở \qty{20}{aa/s}.

1. Phiên mã mất bao lâu?
2. Dịch mã mất bao lâu?
3. Hãy cộng chúng. Tổng là giây, phút hay giờ?
:::

::: exercise exr:f1-09-ribosome-count {level=2 kind=estimation}
Một *E. coli* đang lớn giữ khoảng \qty{3e6}{} protein, mỗi protein dài khoảng \qty{300}{aa}, và phải gấp đôi chúng trong một thời gian phân chia \qty{1200}{s}. Mỗi ribosome làm việc ở \qty{20}{aa/s}.

1. Tế bào phải tạo bao nhiêu liên kết amino acid trong một lần phân chia?
2. Một ribosome tạo bao nhiêu liên kết trong \qty{1200}{s}?
3. Hãy chia để tìm số ribosome cần, và so sánh nó với con số đo được vài chục nghìn.
:::

::: exercise exr:f1-09-floor {level=2 kind=derivation}
Bắt đầu từ $N_\mathrm{r} = N_\mathrm{p} N_\mathrm{aa} / (k_\mathrm{r} t)$, số ribosome cần để gấp đôi protein trong một thời gian $t$.

1. Hãy sắp xếp lại nó để cho thời gian phân chia $t$ theo số ribosome $N_\mathrm{r}$.
2. Từ kết quả của bạn, hãy nói một tế bào phải làm gì để phân chia nhanh hơn.
3. Hãy cho một lí do tế bào không thể cứ làm vậy mãi không giới hạn.
:::

::: exercise exr:f1-09-human-protein {level=2 kind=computation}
Một ribosome trong một tế bào của bạn dựng ở khoảng \qty{4}{aa/s}, chậm hơn \qty{20}{aa/s} của một *E. coli* nhanh. Một protein người trung bình khoảng \qty{400}{aa}.

1. Một protein người điển hình mất bao lâu để dựng?
2. Nó chậm hơn khoảng hệ số bao nhiêu so với dựng một protein vi khuẩn 300 amino acid ở \qty{20}{aa/s}?
:::

::: exercise exr:f1-09-geometric-mean {level=2 kind=computation}
Tốc độ chạc được cho là một khoảng, khoảng \qty{500}{nt/s} tới \qty{1000}{nt/s}.

1. Hãy tìm trung bình thường của hai đầu.
2. Hãy tìm trung bình nhân, căn bậc hai của tích của chúng.
3. Cái nào là điểm giữa trung thực của một khoảng trải qua một hệ số, và vì sao?
:::

::: exercise exr:f1-09-threading-lab {level=3 kind=data}
Hãy thực hiện @lab:f1-09-threading-beads và báo cáo công việc của bạn.

1. Hãy cho cả ba thời gian xâu của bạn, không chỉ trung bình của chúng, và tốc độ tính bằng hạt mỗi giây cho mỗi lượt.
2. Hãy nêu tốc độ tổng hợp của bạn như một khoảng trung thực, từ lượt chậm nhất tới lượt nhanh nhất, kèm một giá trị giữa.
3. Dùng tốc độ giữa của bạn và @eq:f1-09-build-time, hãy dự đoán thời gian cho một chuỗi 250 hạt, rồi so sánh với thời gian đo được của bạn. Hãy nêu một điều có thể đã làm một lượt chậm hơn tốc độ thật của bạn.
:::

::: exercise exr:f1-09-parallel-lines {level=3 kind=estimation}
Một hệ gene người khoảng \qty{3.2e9}{} cặp base. Một chạc chép ở khoảng \qty{1000}{nt/s}.

1. Một chạc đơn sẽ cần bao lâu để chép cả hệ gene, tính bằng ngày?
2. Một tế bào người chép hệ gene của nó trong khoảng 8 giờ. Phải có khoảng bao nhiêu chạc chạy cùng lúc để làm điều này, nếu mỗi chạc vẫn chạy ở \qty{1000}{nt/s}?
3. Trong một hay hai câu, hãy nói đây là cùng mẹo mà tế bào *E. coli* đã dùng như thế nào, và bạn gặp nó lần đầu ở đâu trong chương.
:::

::: exercise exr:f1-09-time-budget {level=3 kind=estimation}
Một *E. coli* nhanh phân chia trong khoảng \qty{1200}{s}. Trong thời gian đó nó phải dựng một bản sao thứ hai đầy đủ của chính nó.

1. Một protein điển hình mất khoảng \qty{15}{s} để dựng trên một ribosome. Một ribosome đơn có thể dựng bao nhiêu protein, cái này sau cái kia, trong một thời gian phân chia?
2. Tế bào cần khoảng \qty{3e6}{} protein. Phải mất bao nhiêu ribosome, mỗi ribosome làm việc một mình từng protein một lần, để dựng tất cả chúng trong một lần phân chia? Hãy so sánh với đáp số của bạn cho @exr:f1-09-ribosome-count.
3. Trong một hay hai câu, hãy nói vì sao đếm cả protein theo chuỗi cho cùng con số như đếm các liên kết amino acid, và điều này nói gì với bạn về cái sàn dưới thời gian phân chia.
:::
