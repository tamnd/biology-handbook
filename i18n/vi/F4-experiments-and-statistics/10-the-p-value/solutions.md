---
title: Lời giải
source: content/F4-experiments-and-statistics/10-the-p-value/solutions.md
source_hash: d4619035
translator: agent:f4-ch10
reviewed_by: ""
---

## Bạn đã sẵn sàng chưa?

::: answer chk:f4-10-ready
1. Hiệu là 20 nhịp mỗi phút, và nhóm thứ hai là nhóm cao hơn trong hai nhóm.
2. Trong nhiều lần tung, khoảng một nửa ra ngửa. Một xác suất 0,05 là 5 trên mỗi 100.
3. Độ trải của các hiệu đã xáo là phân phối không: các khoảng cách mà ngẫu nhiên tự nó tung ra khi phép điều trị chẳng làm gì.
4. Không. Một phép thử dương tính ở 99 trên 100 người có bệnh cho cơ hội một phép thử dương tính với điều kiện có bệnh, không phải cơ hội có bệnh với điều kiện một phép thử dương tính. Với cái thứ hai bạn còn cần biết bệnh phổ biến đến đâu.
5. Bạn đếm phần các cột, theo diện tích, nằm bên phải chiều cao cho trước, trên toàn bộ biểu đồ tần suất.
:::

## Tự kiểm

::: answer chk:f4-10-read-tail
Giá trị p là $1150 / 5000 = 0.23$. Trong một thế giới nơi phép điều trị chẳng làm gì, ngẫu nhiên tự nó vươn xa bằng khoảng cách thật khoảng 23 lần trên 100, nên dữ liệu khớp đủ tốt với không có hiệu ứng và không cho lí do nào để loại bỏ nó.
:::

::: answer chk:f4-10-small-large
Với giá trị p bằng 0,002, ngẫu nhiên tự nó khi không có hiệu ứng sẽ vươn xa bằng dữ liệu chỉ khoảng hai lần trên một nghìn, nên hiếm. Với 0,4, nó sẽ vươn xa thế khoảng 40 lần trên 100, nên thường. Kết quả với giá trị p bằng 0,002 khớp kém hơn với ý tưởng không có hiệu ứng.
:::

::: answer chk:f4-10-swap
Tờ báo đã tráo xác suất của dữ liệu với điều kiện không có hiệu ứng lấy xác suất không có hiệu ứng với điều kiện dữ liệu. 0,01 nghĩa là, nếu thuốc chẳng làm gì, ngẫu nhiên tự nó sẽ cho một kết quả cực đoan ít nhất bằng cái này khoảng 1 lần trên 100. Nó không cho cơ hội thuốc có tác dụng.
:::

::: answer chk:f4-10-size
Một mẫu 50.000 ghim được cả một khoảng cách nhỏ xíu đủ chặt để loại trừ số không, nên giá trị p nhỏ. Cỡ của khoảng cách, một mức tăng 0,1 phần trăm, mới là cái cho bạn biết liệu nó có quan trọng hay không, và một mức tăng nhỏ đến thế quá nhỏ để thay đổi chế độ ăn của ai. Giá trị p trả lời dữ liệu loại trừ không-hiệu-ứng tốt đến đâu, không phải hiệu ứng lớn bao nhiêu.
:::

::: answer chk:f4-10-significant-means
Người đọc đã đọc vào rằng chế độ ăn có tác dụng tốt, điều này nói về cỡ hiệu ứng, và rằng mức giảm lớn, điều này cũng nói về cỡ. Có ý nghĩa ở 0,05 chỉ nghĩa là giá trị p đã rơi bằng hoặc dưới vạch, không phải hiệu ứng lớn hay quan trọng.
:::

::: answer chk:f4-10-move-line
Mức bảo vệ bạn chỉ khi nó được cố định trước dữ liệu, để dữ liệu không thể chọn vạch hợp với chúng. Nếu bạn đọc giá trị p trước rồi mới đặt vạch để bao nó, bạn đã chọn một kết quả, không phải một mức, và kết quả ấy không mang chút bảo vệ nào mà vạch được dựng để cho.
:::

::: answer chk:f4-10-name-mistakes
Gọi là có ý nghĩa: lời gọi đúng khi có một hiệu ứng thật, và nó là một sai lầm loại I, một báo động giả, khi không có hiệu ứng thật. Gọi là không có ý nghĩa: lời gọi đúng khi không có hiệu ứng thật, và nó là một sai lầm loại II, một hiệu ứng bị bỏ sót, khi có một hiệu ứng thật.
:::

::: answer chk:f4-10-tighten
Một vạch chặt hơn ở 0,01 làm báo động giả hiếm hơn, bởi ngẫu nhiên vượt cái vạch chặt hơn ít lần hơn, và làm hiệu ứng bị bỏ sót thường hơn, bởi một hiệu ứng thật cũng khó bị đẩy qua cái vạch chặt hơn. Một thay đổi duy nhất hạ cả hai cùng lúc là thu thêm dữ liệu, điều làm sắc cả phép thử.
:::

::: answer chk:f4-10-base-rate-count
Trong 1.000 phép thử, 200 ý tưởng là thật và 800 đã chết. Các cái đã chết cho $0.05 \times 800 = 40$ báo động giả, và các cái thật cho $0.8 \times 200 = 160$ phát trúng thật, nên $40 + 160 = 200$ kết quả có ý nghĩa. Phần sai là $40 / 200 = 0.2$, nên 1 kết quả có ý nghĩa trên 5 là sai.
:::

::: answer chk:f4-10-raise-base-rate
Hai kết quả không đáng được tin ngang nhau bởi tỉ lệ nền sau chúng khác nhau. Dự đoán từ sinh học đã biết có một tỉ lệ nền cao, nên một kết quả có ý nghĩa có khả năng là một phát trúng thật; cuộc sàng mù năm trăm gen có một tỉ lệ nền thấp, nên nhiều kết quả có ý nghĩa của nó là báo động giả. Đại lượng tạo nên khác biệt là tỉ lệ nền, việc ý tưởng có khả năng là thật đến đâu trước phép thử.
:::

::: answer chk:f4-10-recall
1. Giá trị p là cơ hội, nếu phép điều trị chẳng làm gì, của một kết quả xa cái không-hiệu-ứng ít nhất bằng cái bạn thấy.
2. Nó không phải cơ hội phép điều trị chẳng làm gì, không phải cơ hội kết quả là may rủi, và không phải một thước đo hiệu ứng lớn bao nhiêu.
3. Mức ý nghĩa là giá trị p lớn nhất bạn đồng ý gọi là đáng ngạc nhiên, đặt trước khi bạn nhìn để dữ liệu không thể chọn vạch hợp với chúng.
4. Một sai lầm loại I là một báo động giả, xảy ra khi không có hiệu ứng thật; một sai lầm loại II là một hiệu ứng bị bỏ sót, xảy ra khi có một hiệu ứng thật.
5. Khi ý tưởng được thử hiếm khi là thật, nhiều ý tưởng đã chết cho đủ báo động giả để lấn át các phát trúng thật, nên một phần các kết quả có ý nghĩa là sai ngay cả khi vạch được giữ ở 0,05.
6. Giá trị p chỉ nói dữ liệu loại trừ không-hiệu-ứng tốt đến đâu, nên bạn báo cáo cỡ hiệu ứng và khoảng của nó để nói phép điều trị làm bao nhiêu và bạn đã ghim nó chặt đến đâu. (Điều này đi tiếp tới phép thử hai nhóm của Chương 11.)
:::

## Bài tập

::: answer exr:f4-10-say-what
Giá trị p là cơ hội, tính dựa trên giả định phép điều trị chẳng làm gì, của một kết quả xa cái không-hiệu-ứng ít nhất bằng cái bạn thấy.
:::

::: solution exr:f4-10-say-what
Một câu đầy đủ có hai phần. Giả định ở đầu: phép điều trị chẳng làm gì, thế giới của phép xáo. Loại kết quả nó đếm: một cái xa cái không-hiệu-ứng ít nhất bằng cái đã thấy, theo cả hai hướng với một phép thử hai phía. Ghép lại, giá trị p là cơ hội, nếu phép điều trị chẳng làm gì, của một kết quả cực đoan ít nhất bằng cái đã quan sát. Mọi câu thiếu giả định, hoặc nói cơ hội phép điều trị có tác dụng, đều sai.
:::

::: answer exr:f4-10-compute-p
1. $250 / 10000 = 0.025$. 2. $1200 / 4000 = 0.3$. 3. $8 / 2000 = 0.004$.
:::

::: solution exr:f4-10-compute-p
Giá trị p là tỉ lệ các lần xáo vươn xa số không ít nhất bằng khoảng cách thật, nên bạn chia số đếm cho số lần xáo. 1. $250 / 10000 = 0.025$. 2. $1200 / 4000 = 0.3$. 3. $8 / 2000 = 0.004$. Cái thứ ba nhỏ bởi chỉ 8 trên 2.000 lần xáo vươn xa thế, nhưng nó không bằng không, bởi số đếm không bao giờ có thể rơi xuống dưới số lần xáo thật sự vươn xa thế.
:::

::: answer exr:f4-10-not-list
Một giá trị p không phải cơ hội phép điều trị chẳng làm gì, cái sẽ trả lời không có hiệu ứng có khả năng đến đâu với điều kiện dữ liệu. Nó không phải cơ hội kết quả là may rủi, cái sẽ trả lời xác suất của chính giả định không-hiệu-ứng. Nó không phải một thước đo hiệu ứng lớn bao nhiêu, cái sẽ trả lời phép điều trị làm bao nhiêu.
:::

::: solution exr:f4-10-not-list
Mỗi cách đọc sai khớp với một câu hỏi thật mà giá trị p không trả lời. Cơ hội phép điều trị chẳng làm gì là xác suất không có hiệu ứng với điều kiện dữ liệu, ngược với cái giá trị p tính. Cơ hội kết quả là may rủi là xác suất của giả định không-hiệu-ứng, điều mà một con số tính bên trong giả định ấy không thể cho. Cỡ hiệu ứng là phép điều trị thay đổi kết cục bao nhiêu, điều bạn đọc khỏi hiệu ứng và khoảng của nó, không phải khỏi giá trị p, bởi một hiệu ứng nhỏ xíu trong một mẫu lớn vẫn có thể cho một giá trị p nhỏ.
:::

::: answer exr:f4-10-two-sided
1. $(180 + 160) / 10000 = 340 / 10000 = 0.034$. 2. Bạn chưa gọi hướng từ trước, nên một khoảng cách lớn bằng theo hướng kia hẳn cũng khiến bạn ngạc nhiên ngang vậy, và một phép đếm trung thực bao gồm cả hai đuôi.
:::

::: solution exr:f4-10-two-sided
1. Một kết quả xa số không ít nhất bằng nghĩa là xa ít nhất bằng theo cả hai hướng, nên bạn cộng hai số đếm đuôi: $180 + 160 = 340$, và $340 / 10000 = 0.034$. 2. Trước phép thử bạn chưa biết phép điều trị sẽ đẩy kết quả theo hướng nào, nên cả hai hướng tính là cực đoan ít nhất bằng. Chỉ đếm cái đuôi bạn tình cờ rơi vào sẽ giảm nửa giá trị p và thưởng bạn vì một hướng bạn chưa dự đoán, đó là lí do giá trị hai phía là mặc định trung thực.
:::

::: answer exr:f4-10-name-the-two
Một sai lầm loại I là một báo động giả: bạn gọi một kết quả là có ý nghĩa khi phép điều trị chẳng làm gì, và tỉ lệ của nó nhiều nhất bằng mức $\alpha$. Một sai lầm loại II là một hiệu ứng bị bỏ sót: bạn gọi một kết quả là không có ý nghĩa khi phép điều trị thật sự có tác dụng, và tỉ lệ của nó tăng khi nghiên cứu nhỏ hoặc hiệu ứng nhỏ.
:::

::: solution exr:f4-10-name-the-two
Hai sai lầm sống trong các trạng thái khác nhau của thế giới. Một sai lầm loại I xảy ra khi không có hiệu ứng thật, thế mà giá trị p vượt vạch do ngẫu nhiên. Tỉ lệ của nó nhiều nhất bằng mức $\alpha$ bạn chọn, bởi $\alpha$ là mức trần cho phần các phép điều trị đã chết lọt qua. Một sai lầm loại II xảy ra khi có một hiệu ứng thật, thế mà phép thử không đạt vạch; tỉ lệ của nó không có một giá trị duy nhất, bởi nó tùy cỡ hiệu ứng, độ trải của các phép đo và cỡ mẫu. Cơ hội bắt được một hiệu ứng thật, điều ngược với một sai lầm loại II, là lực của phép thử.
:::

::: answer exr:f4-10-base-rate
1. 200 thật và 1.800 đã chết. 2. $0.05 \times 1800 = 90$ báo động giả. 3. $0.8 \times 200 = 160$ phát trúng thật. 4. $90 / (90 + 160) = 90 / 250 = 0.36$, nên 36 phần trăm các kết quả có ý nghĩa là sai.
:::

::: solution exr:f4-10-base-rate
1. Một ý tưởng trên 10 trong 2.000 là thật, nên 200 là thật và 1.800 đã chết. 2. Vạch cho một phần $\alpha = 0.05$ các ý tưởng đã chết lọt qua, nên $0.05 \times 1800 = 90$ báo động giả. 3. Lực bắt được một phần 0,8 các ý tưởng thật, nên $0.8 \times 200 = 160$ phát trúng thật. 4. Các kết quả có ý nghĩa đếm được $90 + 160 = 250$, và phần sai là $90 / 250 = 0.36$. Hơn một phần ba các kết quả có ý nghĩa là sai, dù tỉ lệ báo động giả được giữ ở 5 phần trăm, bởi các ý tưởng đã chết đông hơn hẳn các ý tưởng thật.
:::

::: answer exr:f4-10-small-p-small-effect
1. Giá trị p nhỏ nói dữ liệu loại trừ một mức giảm bằng không một cách dễ dàng; nó không nói mức giảm lớn, và 0,2 đơn vị là nhỏ xíu. 2. Giá trị p lớn nói mẫu nhỏ không thể loại trừ số không; nó không nói phép điều trị chẳng làm gì, bởi mức giảm 8 đơn vị có thể quan trọng. 3. Thử nghiệm thứ nhất: cỡ quan trọng hơn, bởi hiệu ứng là thật nhưng quá nhỏ để giúp ích. Thử nghiệm thứ hai: cỡ cũng quan trọng hơn, bởi hiệu ứng có thể giúp ích nhưng chưa được chứng minh.
:::

::: solution exr:f4-10-small-p-small-effect
1. Với 40.000 người, cả một mức giảm 0,2 đơn vị cũng được ghim đủ chặt để loại trừ số không, nên giá trị p dưới 0,001. Điều đó cho bạn biết mức giảm là thật, không phải nó lớn; một mức giảm 0,2 đơn vị chẳng giúp bệnh nhân nào. 2. Với 25 người, mẫu không thể loại trừ số không dù mức giảm ra sao, nên giá trị p bằng 0,3. Điều đó không nghĩa là thuốc chẳng làm gì; mức giảm 8 đơn vị là loại sẽ quan trọng, và nghiên cứu chỉ quá nhỏ để phân định. 3. Trong cả hai thử nghiệm, cỡ hiệu ứng, đọc cùng với khoảng của nó, mới là cái cho một bệnh nhân biết thuốc có đáng dùng hay không; giá trị p một mình sẽ gọi hiệu ứng tầm thường là một chiến thắng và cái hứa hẹn là một thất bại.
:::

::: answer exr:f4-10-tighten-line
1. Báo động giả hiếm hơn. 2. Hiệu ứng bị bỏ sót thường hơn. 3. Thu thêm dữ liệu, điều làm sắc cả phép thử và đẩy các hiệu ứng thật ra khỏi vạch mà không nâng tỉ lệ báo động giả, ở nơi dời vạch chỉ đánh đổi một sai lầm lấy cái kia.
:::

::: solution exr:f4-10-tighten-line
1. Một vạch chặt hơn ở 0,001 bị ngẫu nhiên vượt ít lần hơn, nên tỉ lệ báo động giả giảm từ nhiều nhất 1 trên 20 xuống nhiều nhất 1 trên 1.000. 2. Cùng cái vạch chặt hơn ấy khó cho một hiệu ứng thật vượt qua, nên nhiều hiệu ứng thật hơn không đạt nó và hiệu ứng bị bỏ sót thường hơn; lực giảm. 3. Dời vạch chỉ chuyển trọng lượng giữa hai sai lầm. Thu thêm dữ liệu làm hẹp phân phối không và nâng lực cùng lúc, nên một hiệu ứng thật rơi ra khỏi vạch trong khi tỉ lệ báo động giả giữ ở mức bạn đặt. Thêm dữ liệu là nước đi duy nhất hạ cả hai.
:::

::: answer exr:f4-10-read-off
1. 280 lần xáo. 2. $280 / 10000 = 0.028$. 3. Có, có ý nghĩa ở $\alpha = 0.05$, bởi $0.028 \le 0.05$. Nó nghĩa là dữ liệu khớp kém đủ mức với không-hiệu-ứng để vượt vạch; nó không nghĩa là hiệu ứng lớn hay kết quả đã được chứng minh.
:::

::: solution exr:f4-10-read-off
1. Khoảng cách thật là 6 hạt, nên các lần xáo xa số không ít nhất bằng là những cái trong thùng 6 trở lên, chứa 280. 2. Giá trị p là tỉ lệ của chúng trong tất cả các lần xáo, $280 / 10000 = 0.028$. 3. Vì $0.028 \le 0.05$, kết quả có ý nghĩa ở vạch ấy. Đó là tất cả những gì từ này nghĩa: giá trị p đã rơi bằng hoặc dưới mức đã chọn. Để biết liệu hiệu ứng có quan trọng, bạn vẫn sẽ nhìn cỡ của khoảng cách và khoảng của nó.
:::

::: answer exr:f4-10-estimate-field
1. Khoảng 6.900 phép thử. 2. Khoảng 330 trong 500 là báo động giả. 3. Hơn một nửa các kết quả có ý nghĩa của lĩnh vực là sai, nên một cái đơn lẻ, tự nó, có khả năng là một báo động giả ngang với là một hiệu ứng thật.
:::

::: solution exr:f4-10-estimate-field
1. Mỗi phép thử kết thúc là có ý nghĩa hoặc như một báo động giả, với cơ hội $(1 - 0.05) \times 0.05 = 0.0475$, hoặc như một phát trúng thật, với cơ hội $0.05 \times 0.5 = 0.025$, nên cơ hội một kết quả có ý nghĩa mỗi phép thử vào khoảng $0.0725$. Để điều này cho 500 kết quả bạn cần khoảng $500 / 0.0725 \approx 6900$ phép thử. 2. Các báo động giả đếm được khoảng $6900 \times 0.0475 \approx 330$. 3. Vậy khoảng 330 trong 500 kết quả công bố là báo động giả, nghĩa là một kết quả có ý nghĩa đơn lẻ từ lĩnh vực tỉ lệ nền thấp này có khả năng sai hơn là đúng và cần một lần lặp trước khi bạn tin nó.
:::

::: answer exr:f4-10-transposed
1. Nhà bình luận đã tráo cơ hội một phép thử dương tính với điều kiện có tình trạng lấy cơ hội có tình trạng với điều kiện một phép thử dương tính. 2. Bạn sẽ cần tỉ lệ nền, tình trạng phổ biến đến đâu trong nhóm được thử. 3. Đó là cùng phép tráo như đọc một giá trị p bằng 0,05 là một 5 phần trăm cơ hội phép điều trị chẳng làm gì; cả hai đọc một xác suất có điều kiện theo chiều ngược.
:::

::: solution exr:f4-10-transposed
1. Một phép thử dương tính ở 95 trên 100 người có tình trạng cho cơ hội một phép thử dương tính với điều kiện có tình trạng, 0,95. Cơ hội có tình trạng với điều kiện một phép thử dương tính đọc theo chiều kia và là một con số khác. 2. Để tính nó bạn cần tỉ lệ nền, phần nhóm được thử có tình trạng; khi tình trạng hiếm, hầu hết các phép thử dương tính đến từ nhiều người khỏe mạnh và cơ hội có tình trạng với điều kiện một phép thử dương tính là thấp. 3. Đây là xác suất có điều kiện bị tráo của @sec:what-it-is-not: giá trị p là cơ hội của dữ liệu với điều kiện không có hiệu ứng, và đọc nó như cơ hội không có hiệu ứng với điều kiện dữ liệu là cùng bước đi ngược ấy.
:::

::: hint exr:f4-10-derive-share
Trong $N$ phép thử, một phần $b$ là thật và một phần $1 - b$ đã chết. Các cái đã chết cho báo động giả ở tỉ lệ $\alpha$, và các cái thật cho phát trúng thật ở tỉ lệ $w$. Hãy viết hai số đếm, rồi đặt số báo động giả trên tổng của hai. Hãy tìm thừa số chung $N$ ở tử và mẫu.
:::

::: answer exr:f4-10-derive-share
1. Báo động giả $= N(1 - b)\alpha$. 2. Phát trúng thật $= Nbw$. 3. Phần sai $= \dfrac{(1 - b)\alpha}{(1 - b)\alpha + bw}$, với $N$ triệt tiêu khỏi tử và mẫu. 4. Với $b = 0.1$, $\alpha = 0.05$, $w = 0.8$ nó là $\dfrac{0.045}{0.045 + 0.08} = \dfrac{0.045}{0.125} = 0.36$, khớp với trường hợp đã tính.
:::

::: hint exr:f4-10-design-screen
Hãy hỏi ở mỗi giai đoạn sai lầm nào rẻ và sai lầm nào đắt. Ở giai đoạn đầu một báo động giả bị bắt sau đó nhưng một hiệu ứng bị bỏ sót thì mất luôn. Ở giai đoạn hai một báo động giả đưa một hợp chất đã chết đi tiếp như một phát trúng.
:::

::: answer exr:f4-10-design-screen
1. Đặt một vạch lỏng ở giai đoạn đầu, bởi một hiệu ứng bị bỏ sót làm mất luôn một loại thuốc thật trong khi một báo động giả bị phép thử thứ hai bắt; một vạch lỏng giữ lực cao. 2. Đặt một vạch chặt ở giai đoạn hai, bởi một báo động giả ở đó đưa một hợp chất đã chết đi tiếp như một phát hiện; một vạch chặt phòng điều đó. 3. Giai đoạn đầu lỏng hiếm khi bỏ một loại thuốc thật, và giai đoạn hai chặt hiếm khi cho một cái đã chết qua, nên cặp này giữ cả tỉ lệ hiệu ứng bị bỏ sót lẫn tỉ lệ báo động giả đều thấp, điều một vạch duy nhất đặt ở bất cứ đâu trên thang không thể làm.
:::

::: hint exr:f4-10-critique
Hãy chép tuyên bố và mức từng từ trước. Rồi kiểm lời văn với bốn cách đọc sai: nó có coi có ý nghĩa là lớn, là đã chứng minh, là cơ hội không có hiệu ứng, hay là cơ hội may rủi không? Cuối cùng, hãy hỏi cái gì còn thiếu: cỡ hiệu ứng, khoảng của nó, và ý tưởng có khả năng đến đâu trước phép thử.
:::

::: answer exr:f4-10-critique
Một câu trả lời mạnh trích tuyên bố và mức chính xác, chỉ ra bất kì lời văn nào đọc có ý nghĩa là lớn, đã chứng minh hay như một xác suất phép điều trị chẳng làm gì, và gọi tên cái bản tường thuật bỏ sót: cỡ hiệu ứng, khoảng của nó và một cảm nhận về tỉ lệ nền sau tuyên bố. Nó phán xét liệu tỉ lệ nền là cao, như với một dự đoán có cơ sở vững, hay thấp, như với một cuộc rà qua nhiều biến, và nói rằng một tỉ lệ nền thấp làm một kết quả có ý nghĩa đơn lẻ yếu cho tới khi nó lặp lại.
:::

::: hint exr:f4-10-replication
Hãy chia 300 thành hiệu ứng thật và báo động giả theo phần 1-trên-3. Một hiệu ứng thật lặp lại thành có ý nghĩa với lực, 0,8; một báo động giả lặp lại chỉ do ngẫu nhiên, ở tỉ lệ $\alpha = 0.05$. Rồi đặt các hiệu ứng thật lặp lại trên tất cả các kết quả lặp lại.
:::

::: answer exr:f4-10-replication
1. Trong 300, một phần ba là hiệu ứng thật, nên 100 hiệu ứng thật và 200 báo động giả. 2. Các hiệu ứng thật lặp lại ở lực 0,8, nên $0.8 \times 100 = 80$ lặp lại; các báo động giả lặp lại ở tỉ lệ 0,05, nên $0.05 \times 200 = 10$ lặp lại. 3. Trong $80 + 10 = 90$ kết quả có ý nghĩa lần thứ hai, $80 / 90 \approx 0.89$ là hiệu ứng thật, lên từ 1 trên 3 trước khi lặp. Một lần lặp giúp ích bởi một hiệu ứng thật trở lại hầu hết các lần bạn nhìn, trong khi một báo động giả hiếm khi đánh trúng hai lần.
:::
