---
title: Lời giải
source: content/F1-biology-by-the-numbers/09-the-speed-of-making/solutions.md
source_hash: 9cda5357
translator: agent:f1-ch09
reviewed_by: ""
---

## Bạn đã sẵn sàng chưa?

::: answer chk:f1-09-ready
1. Một protein là một chuỗi amino acid, và một protein vi khuẩn điển hình gồm khoảng 300 amino acid (200 tới 400).
2. Khoảng ba triệu phân tử protein trong một tế bào *E. coli* đang lớn.
3. Một phần nhỏ của giây. Một protein nhỏ băng qua bề rộng của một tế bào *E. coli* bằng một bước đi ngẫu nhiên trong ít hơn hẳn một giây.
4. $200 / 10 = \qty{20}{s}$.
5. Trung bình nhân, căn bậc hai của tích của hai đầu.
:::

## Tự kiểm tra

::: answer chk:f1-09-what-is-rate
Một tốc độ tổng hợp là số đơn phân mà một cỗ máy thêm vào một chuỗi đang lớn mỗi giây. Tốc độ của một ribosome tính bằng amino acid mỗi giây, bởi nó thêm amino acid vào một protein; tốc độ của một DNA polymerase tính bằng nucleotide mỗi giây, bởi nó thêm nucleotide vào một sợi DNA.
:::

::: answer chk:f1-09-build-time
Thời gian là chiều dài chia cho tốc độ, $t = N/k$. Với một RNA 600 nucleotide ở 60 nucleotide mỗi giây, $t = \qty{600}{nt} / \qty{60}{nt/s} = \qty{10}{s}$.
:::

::: answer chk:f1-09-protein-time
Ở 20 amino acid mỗi giây, $t = \qty{300}{aa} / \qty{20}{aa/s} = \qty{15}{s}$. Một protein 1200 amino acid dài gấp bốn lần, nên nó mất gấp bốn lần, $\qty{1200}{aa} / \qty{20}{aa/s} = \qty{60}{s}$, khoảng một phút.
:::

::: answer chk:f1-09-rate-varies
Tốc độ của ribosome được định bởi trạng thái của tế bào, không phải bởi riêng ribosome. Một tế bào sinh trưởng nhanh giữ nhiều hơn các bộ phận và năng lượng mà một ribosome cần cho mỗi bước, nên mỗi bước nhanh hơn, tới khoảng 20 amino acid mỗi giây; một tế bào chậm chạy chúng gần 12. Hãy viết con số kèm điều kiện của nó: "khoảng 20 mỗi giây trong một *E. coli* sinh trưởng nhanh ở nhiệt độ cơ thể".
:::

::: answer chk:f1-09-order
Chậm nhất trước: ribosome ở khoảng 20 amino acid mỗi giây, RNA polymerase ở khoảng 60 nucleotide mỗi giây, DNA polymerase ở khoảng 1000 nucleotide mỗi giây. Một tế bào có thể cho phép một ribosome chậm bởi nó chạy hàng chục nghìn ribosome cùng lúc, nên đám đông theo kịp; nó không thể cho phép một DNA polymerase chậm bởi nó chỉ có một hệ gene để chép và ít sự giúp đỡ song song, nên dây đó được dựng để nhanh.
:::

::: answer chk:f1-09-transcribe
Thông điệp mất $t = \qty{1200}{nt} / \qty{60}{nt/s} = \qty{20}{s}$ để phiên mã. Protein mất $t = \qty{400}{aa} / \qty{20}{aa/s} = \qty{20}{s}$ để dịch mã. Hai bước mất khoảng cùng thời gian, vài chục giây cùng nhau.
:::

::: answer chk:f1-09-one-vs-two
Hai chạc bắt đầu từ một điểm khởi đầu và chép theo hai hướng ngược nhau, nên mỗi chạc chỉ phủ một nửa vòng, $\qty{2.3e6}{nt}$, và chúng hoàn thành cùng lúc. Một nửa chiều dài ở cùng tốc độ là một nửa thời gian, nên khoảng 40 phút chứ không phải 77. Nó không phải một phần tư, bởi chỉ hai chạc bắt đầu từ một điểm khởi đầu, không phải bốn.
:::

::: answer chk:f1-09-overlap
Tế bào bắt đầu một vòng chép mới ở điểm khởi đầu trước khi vòng cuối kết thúc, nên vòng mang các chạc lồng vào nhau từ hơn một vòng cùng lúc. Một bản chép mới bắt đầu mỗi 20 phút dù mỗi bản mất 40 để hoàn thành, nên một vòng đầy đủ sẵn sàng cho mỗi tế bào con ở mỗi lần phân chia.
:::

::: answer chk:f1-09-ribosome-count
Tế bào phải tạo $\qty{3e6}{} \times \qty{300}{aa} \approx \qty{1e9}{}$ liên kết trong một lần phân chia. Một ribosome tạo $\qty{20}{aa/s} \times \qty{1200}{s} = \qty{2.4e4}{}$ liên kết trong thời gian đó. Vậy số cần là $\qty{1e9}{} / \qty{2.4e4}{} \approx \qty{4e4}{}$, khoảng bốn mươi nghìn. Nó yên tâm bởi một kính hiển vi đếm được vài chục nghìn ribosome trong một tế bào như vậy: một con số suy ra từ công việc khớp với một con số đo được, nên cả hai đáng tin hơn.
:::

::: answer chk:f1-09-floor
Từ $t = N_\mathrm{p} N_\mathrm{aa} / (k_\mathrm{r} N_\mathrm{r})$, thời gian phân chia giảm khi số ribosome tăng, nên để phân chia nhanh hơn một tế bào chạy nhiều ribosome hơn. Nó không thể làm vậy không giới hạn, bởi một ribosome tự nó được dựng từ protein và RNA, nên phần số ribosome dành để dựng ribosome không thể vượt quá một; sự chen chúc cũng hạn chế bao nhiêu ribosome vừa được.
:::

::: answer chk:f1-09-parallel
Tế bào chép từ nhiều điểm khởi đầu cùng lúc, hàng chục nghìn điểm, nên hàng nghìn chạc chạy song song khắp hệ gene thay vì một hay hai. Bạn gặp mẹo này lần đầu với hai chạc trên vòng *E. coli*, và lại gặp với đám đông ribosome trên các thông điệp của một tế bào: để đi nhanh hơn, hãy chạy nhiều cỗ máy cạnh nhau.
:::

::: answer chk:f1-09-floor-vs-job
Một tốc độ đặt một sàn dưới thời gian cho một cỗ máy: một chạc không thể chép vòng nhanh hơn mức tốc độ cố định của nó cho phép. Nhưng cả công việc có thể chạy trên nhiều cỗ máy cùng lúc, nên cái sàn dưới một cỗ máy không phải là một sàn dưới cả công việc: hai chạc chép vòng trong một nửa thời gian, và hàng chục nghìn điểm khởi đầu chép một hệ gene người trong vài giờ, dù mỗi chạc vẫn chạy ở tốc độ cố định của riêng nó.
:::

## Nhắc lại

::: answer chk:f1-09-recall
1. Một tốc độ tổng hợp là số đơn phân mà một cỗ máy thêm vào một chuỗi đang lớn mỗi giây. Tốc độ của một ribosome tính bằng amino acid mỗi giây, của một DNA polymerase tính bằng nucleotide mỗi giây.
2. $t = N/k$, chiều dài chia cho tốc độ.
3. Khoảng 20 amino acid mỗi giây. Một protein 300 amino acid mất $\qty{300}{aa} / \qty{20}{aa/s} = \qty{15}{s}$.
4. Chậm nhất trước: ribosome ở khoảng 20 amino acid mỗi giây, RNA polymerase ở khoảng 60 nucleotide mỗi giây, DNA polymerase ở khoảng 1000 nucleotide mỗi giây.
5. Khoảng 40 phút với hai chạc. Hai chạc bắt đầu từ một điểm khởi đầu và chép hai nửa ngược nhau của vòng cùng lúc, nên mỗi chạc phủ một nửa chiều dài trong một nửa thời gian.
6. Tế bào bắt đầu một vòng chép mới trước khi vòng cuối kết thúc, nên các vòng chồng lên nhau và một vòng đầy đủ sẵn sàng cho mỗi tế bào con mỗi lần phân chia.
7. Khoảng bốn mươi nghìn ribosome. Nó yên tâm bởi một kính hiển vi đếm được vài chục nghìn trong một tế bào như vậy, nên con số suy ra khớp với con số đo được.
8. Nó chạy nhiều cỗ máy hơn cùng lúc. Chẳng hạn, nhiều ribosome trên một thông điệp, hai chạc trên một vòng, hay hàng chục nghìn điểm khởi đầu trên một hệ gene người.
9. $t = \qty{900}{} / \qty{30}{} = \qty{30}{s}$.
10. Một ribosome được dựng từ protein và RNA, nên làm thêm ribosome tự nó là một việc cho các ribosome. Mức nhanh nhất một tế bào có thể gấp đôi được định bởi các ribosome của nó dựng bộ kế tiếp nhanh thế nào, và không số ribosome nào vượt qua cái sàn đó.
:::

## Bài tập

::: answer exr:f1-09-build-time
1. $t = N/k$. 2. \qty{20}{s}. 3. \qty{20}{s}.
:::

::: solution exr:f1-09-build-time
1. Thời gian là chiều dài chia cho tốc độ, $t = N/k$.
2. $t = \qty{400}{aa} / \qty{20}{aa/s} = \qty{20}{s}$.
3. $t = \qty{1200}{nt} / \qty{60}{nt/s} = \qty{20}{s}$.
:::

::: answer exr:f1-09-true-false
1. Sai. 2. Đúng. 3. Sai. 4. Đúng.
:::

::: solution exr:f1-09-true-false
1. Sai: cỗ máy chạy ở một tốc độ cố định, nên một protein lớn hơn mất lâu hơn, tỉ lệ với chiều dài của nó.
2. Đúng: ở khoảng 1000 nucleotide mỗi giây nó là cỗ nhanh nhất trong ba cỗ.
3. Sai: một protein điển hình mất khoảng 15 giây để dựng, không phải không mất thời gian.
4. Đúng: một tế bào không thể làm nhanh một ribosome, nên nó chạy nhiều ribosome hơn cùng lúc.
:::

::: answer exr:f1-09-order
1. Ribosome \qty{20}{aa/s}, RNA polymerase \qty{60}{nt/s}, DNA polymerase \qty{1000}{nt/s}. 2. Ribosome, RNA polymerase, DNA polymerase. 3. Khoảng 50 lần.
:::

::: solution exr:f1-09-order
1. Ribosome dựng protein ở khoảng \qty{20}{aa/s}, RNA polymerase chép DNA thành RNA ở khoảng \qty{60}{nt/s}, và DNA polymerase chép DNA ở khoảng \qty{1000}{nt/s}.
2. Chậm nhất trước: ribosome, RNA polymerase, DNA polymerase.
3. $1000 / 20 = 50$, nên DNA polymerase nhanh hơn ribosome khoảng năm mươi lần.
:::

::: answer exr:f1-09-protein-time
1. \qty{5}{s}. 2. \qty{50}{s}. 3. \qty{15}{s}; ba đáp số trải từ giây tới khoảng một phút.
:::

::: solution exr:f1-09-protein-time
1. $t = \qty{100}{aa} / \qty{20}{aa/s} = \qty{5}{s}$.
2. $t = \qty{1000}{aa} / \qty{20}{aa/s} = \qty{50}{s}$.
3. $t = \qty{300}{aa} / \qty{20}{aa/s} = \qty{15}{s}$. Các đáp số chạy từ 5 tới 50 giây, nên giây tới khoảng một phút, không bao giờ hàng giờ.
:::

::: answer exr:f1-09-rate-with-growth
1. Không. 2. Nó giữ nhiều bộ phận và năng lượng hơn cho mỗi bước. 3. Khoảng \qty{20}{aa/s} trong một *E. coli* sinh trưởng nhanh ở nhiệt độ cơ thể.
:::

::: solution exr:f1-09-rate-with-growth
1. Không, cùng một ribosome chạy ở các tốc độ khác nhau trong các tế bào khác nhau.
2. Một tế bào sinh trưởng nhanh giữ nhiều hơn các bộ phận đã nạp và năng lượng mà một ribosome cần cho mỗi bước, nên mỗi bước nhanh hơn.
3. Hãy viết mốc kèm điều kiện của nó: khoảng \qty{20}{aa/s} trong một *E. coli* sinh trưởng nhanh ở nhiệt độ cơ thể, giảm tới \qty{12}{aa/s} trong một tế bào chậm.
:::

::: answer exr:f1-09-one-fork
1. Khoảng \qty{4600}{s}, tức khoảng \qty{77}{min}. 2. Không.
:::

::: solution exr:f1-09-one-fork
1. $t = \qty{4.6e6}{nt} / \qty{1000}{nt/s} = \qty{4600}{s}$, tức $4600/60 \approx \qty{77}{min}$.
2. Không. Một chạc cần khoảng 77 phút, dài hơn nhiều so với thời gian phân chia 20 phút, nên một chạc đơn không thể theo kịp.
:::

::: answer exr:f1-09-two-forks
1. Một nửa, khoảng \qty{2.3e6}{nt}. 2. Khoảng \qty{38}{min}. 3. Nó khớp với \qty{40}{min} đo được.
:::

::: solution exr:f1-09-two-forks
1. Hai chạc chia nhau vòng, nên mỗi chạc chép một nửa của nó, khoảng \qty{2.3e6}{nt}.
2. $t = \qty{2.3e6}{nt} / \qty{1000}{nt/s} = \qty{2300}{s}$, tức khoảng \qty{38}{min}.
3. Đây gần với \qty{40}{min} mà Cooper và Helmstetter đo được cho một vòng, nên ước lượng và thí nghiệm khớp nhau.
:::

::: answer exr:f1-09-overlap
1. Khoảng \qty{40}{min}. 2. Nó cho các vòng chồng lên nhau, bắt đầu một vòng mới trước khi vòng cuối kết thúc. 3. Một tế bào nhanh giữ hơn một bản chép của vùng gần điểm khởi đầu.
:::

::: solution exr:f1-09-overlap
1. Nếu việc chép phải là tuần tự, thời gian phân chia ngắn nhất sẽ là một vòng đầy đủ, khoảng \qty{40}{min}.
2. Tế bào bắt đầu một vòng mới ở điểm khởi đầu mỗi thời gian phân chia, nên vòng mang các chạc lồng vào nhau từ hơn một vòng cùng lúc, và một vòng đầy đủ sẵn sàng cho mỗi tế bào con.
3. Nó trả giá bằng cách mang nhiều DNA hơn: một tế bào nhanh giữ hơn một bản chép của vùng gần điểm khởi đầu, nên nó có nhiều DNA hơn một tế bào chậm dù hệ gene là như nhau.
:::

::: answer exr:f1-09-transcribe-translate
1. \qty{15}{s}. 2. \qty{15}{s}. 3. Khoảng \qty{30}{s}, nên giây.
:::

::: solution exr:f1-09-transcribe-translate
1. $t = \qty{900}{nt} / \qty{60}{nt/s} = \qty{15}{s}$.
2. $t = \qty{300}{aa} / \qty{20}{aa/s} = \qty{15}{s}$.
3. Cùng nhau khoảng \qty{30}{s}, vài chục giây, nên đáp số tính bằng giây.
:::

::: answer exr:f1-09-ribosome-count
1. Khoảng \qty{1e9}{} liên kết. 2. Khoảng \qty{2.4e4}{} liên kết. 3. Khoảng \qty{4e4}{} ribosome, khớp với số đếm đo được.
:::

::: solution exr:f1-09-ribosome-count
1. $\qty{3e6}{} \times \qty{300}{aa} = \qty{9e8}{} \approx \qty{1e9}{}$ liên kết.
2. $\qty{20}{aa/s} \times \qty{1200}{s} = \qty{2.4e4}{}$ liên kết trong một lần phân chia.
3. $N_\mathrm{r} = \qty{9e8}{} / \qty{2.4e4}{} \approx \qty{4e4}{}$, khoảng bốn mươi nghìn, nằm trong dải đo được vài chục nghìn.
:::

::: answer exr:f1-09-floor
1. $t = N_\mathrm{p} N_\mathrm{aa} / (k_\mathrm{r} N_\mathrm{r})$. 2. Chạy nhiều ribosome hơn. 3. Phần số ribosome dựng ribosome không thể vượt quá một.
:::

::: solution exr:f1-09-floor
1. Nhân cả hai vế với $t$ và chia cho $N_\mathrm{r}$: $t = N_\mathrm{p} N_\mathrm{aa} / (k_\mathrm{r} N_\mathrm{r})$.
2. Thời gian giảm khi $N_\mathrm{r}$ tăng, nên để phân chia nhanh hơn một tế bào chạy nhiều ribosome hơn.
3. Một ribosome tự nó được dựng từ protein và RNA, nên làm thêm ribosome là một việc cho các ribosome, và phần số ribosome dành theo cách đó không thể vượt quá một. Sự chen chúc cũng hạn chế bao nhiêu ribosome vừa được.
:::

::: answer exr:f1-09-human-protein
1. Khoảng \qty{100}{s}. 2. Chậm hơn khoảng 7 lần.
:::

::: solution exr:f1-09-human-protein
1. $t = \qty{400}{aa} / \qty{4}{aa/s} = \qty{100}{s}$, một chút dưới hai phút.
2. Protein vi khuẩn mất $\qty{300}{aa} / \qty{20}{aa/s} = \qty{15}{s}$, nên protein người chậm hơn $100 / 15 \approx 7$ lần.
:::

::: answer exr:f1-09-geometric-mean
1. 750. 2. Khoảng 707. 3. Trung bình nhân, bởi khoảng trải qua một hệ số.
:::

::: solution exr:f1-09-geometric-mean
1. Trung bình thường là $(500 + 1000)/2 = 750$.
2. Trung bình nhân là $\sqrt{500 \times 1000} = \sqrt{\qty{5e5}{}} \approx 707$, khoảng 700.
3. Trung bình nhân là điểm giữa trung thực, bởi một khoảng trải qua một hệ số có điểm giữa của nó theo lũy thừa, không phải theo lượng bằng nhau. Nó nằm cách mỗi đầu một hệ số bằng nhau.
:::

::: hint exr:f1-09-threading-lab
Hãy giữ cả ba thời gian, không chỉ trung bình: độ trải mới là kết quả thật. Hãy đếm đống hạt trước khi bắt đầu, và bày hạt ra sao cho bạn không mất thời gian tìm. Một mớ rối hay một lỗ nhỏ làm một lượt chậm hơn tốc độ thật của bạn.
:::

::: answer exr:f1-09-threading-lab
Một kết quả mẫu: các thời gian 95, 108 và 120 giây cho 100 hạt, nên các tốc độ khoảng 1,05, 0,93 và 0,83 hạt mỗi giây, một khoảng trung thực khoảng 0,8 tới 1,1 với một giá trị giữa gần 0,9. Ở 0,9 hạt mỗi giây, @eq:f1-09-build-time dự đoán $250 / 0.9 \approx \qty{280}{s}$ cho 250 hạt. Một mớ rối trong đống hạt, một hạt không chịu xâu, hay một lần dừng nghỉ đều có thể làm một lượt chậm hơn tốc độ thật của bạn, đó là vì sao lượt sạch nhanh nhất gần nhất với tốc độ thật của bạn.
:::

::: hint exr:f1-09-parallel-lines
Với số chạc, hãy chia cả chiều dài cho phần một chạc phủ trong thời gian đó: một chạc ở \qty{1000}{nt/s} chạy trong 8 giờ chép $\qty{1000}{nt/s} \times t$ nucleotide. Hãy giữ giây suốt quá trình.
:::

::: answer exr:f1-09-parallel-lines
1. $t = \qty{3.2e9}{nt} / \qty{1000}{nt/s} = \qty{3.2e6}{s}$, tức $\qty{3.2e6}{} / 86400 \approx 37$ ngày.
2. Tám giờ là $\qty{2.88e4}{s}$. Một chạc chép $\qty{1000}{nt/s} \times \qty{2.88e4}{s} \approx \qty{2.9e7}{nt}$ trong thời gian đó, nên tế bào cần khoảng $\qty{3.2e9}{} / \qty{2.9e7}{} \approx 110$ chạc chạy suốt. Thực tế nó kích hoạt hàng chục nghìn điểm khởi đầu, mỗi điểm chỉ kích hoạt trong một đoạn ngắn, chép xong hệ gene thoải mái trong vòng 8 giờ.
3. Đây là cùng mẹo như hai chạc trên vòng *E. coli*: chạy nhiều cỗ máy song song thay vì làm nhanh một cỗ. Bạn gặp nó lần đầu ở @sec:copying-the-genome.
:::

::: hint exr:f1-09-time-budget
Trước hết hãy tìm một ribosome có thể hoàn thành bao nhiêu protein liền nhau trong một thời gian phân chia, bằng cách chia thời gian phân chia cho thời gian cho một protein. Rồi chia cả công việc protein cho các ribosome.
:::

::: answer exr:f1-09-time-budget
1. $\qty{1200}{s} / \qty{15}{s} = 80$ protein, cái này sau cái kia, trên một ribosome đơn.
2. $\qty{3e6}{} / 80 \approx \qty{3.75e4}{} \approx \qty{4e4}{}$ ribosome, cùng bốn mươi nghìn như @exr:f1-09-ribosome-count.
3. Đếm cả protein theo chuỗi gom cùng các liên kết amino acid ấy theo một cách khác: 80 protein mỗi protein 300 amino acid là $\qty{2.4e4}{}$ liên kết, đúng bằng điều một ribosome tạo trong 1200 giây. Cả hai lối đi cho cùng một sàn, bởi cái sàn được định bởi tổng liên kết chia cho tốc độ và thời gian, dù bạn gom chúng thế nào.
:::
