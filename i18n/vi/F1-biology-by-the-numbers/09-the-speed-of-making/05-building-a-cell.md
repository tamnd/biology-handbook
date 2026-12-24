---
title: Dựng nên một tế bào
source: content/F1-biology-by-the-numbers/09-the-speed-of-making/05-building-a-cell.md
source_hash: 2f434ab5
translator: agent:f1-ch09
reviewed_by: ""
---

Một protein đơn mất 15 giây. Cả một tế bào là một công việc ở một thang khác. Để phân chia, một tế bào phải dựng một bản sao thứ hai đầy đủ của mọi thứ nó được làm nên, và phần lớn khối lượng khô của nó là protein. Vậy câu hỏi thật không phải một ribosome mất bao lâu trên một protein, mà là tế bào phải chạy bao nhiêu ribosome cùng lúc để dựng tất cả protein của nó trong thời gian nó có. Đây là nơi ribosome chậm, cẩn thận của @sec:the-ribosome gặp hàng hạt của @sec:the-assembly-line: tế bào không thể làm nhanh một ribosome, nên nó chạy một đám đông ribosome.

Trước hết hãy đếm công việc. Một *E. coli* đang lớn giữ khoảng 3 triệu phân tử protein [@milo2013], mỗi phân tử dài khoảng 300 amino acid [@milo2015]. Vậy toàn bộ hàm lượng protein là khoảng $3 \times 10^6 \times 300 \approx 10^9$ amino acid, một nghìn triệu liên kết phải tạo. Để gấp đôi trong một lần phân chia, các ribosome phải tạo lại chừng ấy liên kết trong một thời gian phân chia. Một tế bào nhanh phân chia trong khoảng 20 phút, hay 1200 giây [@schaechter1958]. Giờ số học của @sec:the-assembly-line chạy ngược: bạn biết công việc và thời gian, và bạn muốn số cỗ máy.

::: estimate est:f1-09-ribosomes (Cần bao nhiêu ribosome để gấp đôi protein trong một lần phân chia?)
Tế bào giữ $N_\mathrm{p} = \qty{3e6}{}$ protein [@milo2013], mỗi protein dài $N_\mathrm{aa} = \qty{300}{aa}$ [@milo2015], nên nó phải tạo khoảng $N_\mathrm{p} N_\mathrm{aa}$ liên kết trong một lần phân chia. Mỗi ribosome làm việc ở $k_\mathrm{r} = \qty{20}{aa/s}$ [@bremer1996], và thời gian phân chia là $t = \qty{1200}{s}$ [@schaechter1958]. Số ribosome cần là tổng công việc chia cho công việc một ribosome làm trong thời gian đó:
$$ N_\mathrm{r} = \frac{N_\mathrm{p} \, N_\mathrm{aa}}{k_\mathrm{r} \, t} = \frac{\qty{3e6}{} \times \qty{300}{aa}}{\qty{20}{aa/s} \times \qty{1200}{s}} \approx \qty{4e4}{}. $$
Khoảng bốn mươi nghìn ribosome, chạy hết công suất cùng nhau, để theo kịp một tế bào gấp đôi mỗi 20 phút.
:::

Con số này đáng dừng lại, bởi bạn có thể kiểm tra nó, và đó là phép thử thật của một ước lượng. Một *E. coli* sinh trưởng nhanh đã được đo là giữ vài chục nghìn ribosome, tăng tới 70,000 trong sinh trưởng nhanh nhất [@bremer1996]. Ước lượng 40,000 nằm gọn trong dải đó. Bạn đã không tra cứu số đếm: bạn dựng nó từ cỡ của công việc protein, tốc độ của một ribosome, và thời gian có sẵn. Khi một con số bạn suy ra khớp với một con số ai đó đã đo, cả hai trở nên đáng tin hơn. Đây là thói quen mà cả quyển sách dạy, làm trên nhà máy bận rộn nhất trong tế bào.

Giờ hãy lật ngược ước lượng và nó nói với bạn một điều tế bào không thể thoát. Hãy sắp xếp lại cùng quan hệ ấy cho thời gian:
$$ t = \frac{N_\mathrm{p} \, N_\mathrm{aa}}{k_\mathrm{r} \, N_\mathrm{r}}. $$ {#eq:f1-09-floor}
Thời gian phân chia giảm khi số ribosome tăng, nên để phân chia nhanh hơn một tế bào chạy nhiều ribosome hơn. Nhưng nó không thể chạy một số không giới hạn. Ribosome lớn, và đám đông mà chúng ngồi trong đó đã đầy một phần tư là đại phân tử, nên có một trần cho số ribosome vừa được (đây là [[macromolecular-crowding]] của Chương 6). Tệ hơn, một ribosome tự nó được dựng từ protein và RNA, nên làm thêm ribosome là một trong các việc mà các ribosome phải làm. Một tế bào phải lớn nhanh hơn thì phải dành một phần lớn hơn các ribosome của nó để dựng ribosome, và phần đó không thể vượt quá một. Cùng nhau các giới hạn này đặt một thời gian phân chia ngắn nhất cho *E. coli*, khoảng 20 phút, dưới mức đó không nỗ lực nào đưa nó xuống được. Tốc độ chế tạo đặt một sàn dưới [[doubling-time>]], chủ đề của một chương sau.

Vậy hai sàn đứng dưới đời sống của một tế bào nhanh, và chương đã chạm tới cả hai. Một vòng chép DNA mất khoảng 40 phút, và tế bào lách qua sàn đó bằng cách cho các vòng chồng lên nhau. Dựng một bản sao thứ hai của tất cả protein cần toàn bộ công việc của vài chục nghìn ribosome, và tế bào không thể lách qua sàn đó chút nào, bởi các ribosome đã làm việc căng và đông nhất mức chúng có thể. Mức nhanh nhất một *E. coli* phân chia, rốt cuộc, được định bởi các ribosome của nó dựng bộ ribosome kế tiếp nhanh thế nào. @fig:f1-09-summary gom cả chuỗi lại.

::: check chk:f1-09-ribosome-count
Hãy cho thấy 40,000 ribosome suy ra thế nào từ 3 triệu protein mỗi protein 300 amino acid, một tốc độ ribosome 20 amino acid mỗi giây, và một thời gian phân chia 1200 giây. Vì sao thật yên tâm khi số đếm đo được là vài chục nghìn?
:::

::: check chk:f1-09-floor
Dùng @eq:f1-09-floor, hãy nói một tế bào phải làm gì để phân chia nhanh hơn, và cho một lí do nó không thể cứ làm vậy mãi không giới hạn.
:::
