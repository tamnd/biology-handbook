---
title: Tỉ lệ nền
source: content/F4-experiments-and-statistics/10-the-p-value/05-the-base-rate.md
source_hash: ba3e2e95
translator: agent:f4-ch10
reviewed_by: ""
---

Một kết quả có ý nghĩa không giống một kết quả đúng, và khoảng cách giữa chúng tùy vào một thứ mà giá trị p không bao giờ thấy: điều bạn đang kiểm tra có thật đến mức nào ngay từ đầu. Đó là tỉ lệ nền. Khi bạn thử nhiều ý tưởng và ít cái trong số đó là thật, một phần đáng ngạc nhiên trong các kết quả có ý nghĩa của bạn là báo động giả, ngay cả với vạch đặt ở 0,05 quen thuộc. Giá trị p cho bạn biết một phép điều trị đã chết sẽ hành xử thế nào; nó không thể cho bạn biết có bao nhiêu phép điều trị bạn đã thử là đã chết ngay từ đầu. Để thấy một kết quả có ý nghĩa có thể sai đến đâu, bạn phải đem tỉ lệ nền ấy vào từ bên ngoài.

Hãy theo một nghìn phép thử trung thực đi qua cái lưới của phần trước. Giả sử rằng, như hay xảy ra trong một màn sàng rộng, chỉ 1 ý tưởng trên 10 là thật, nên 100 trong một nghìn phép điều trị có tác dụng và 900 chẳng làm gì. Đặt vạch ở $\alpha = 0.05$ và cho phép thử một lực bằng 0,8, cao hơn mức nhiều nghiên cứu thật đạt tới. @fig:f4-10-base-rate đếm xem một nghìn kết quả rơi vào đâu.

::: figure fig:f4-10-base-rate {fig=f4-10-base-rate width=0.9 alt="Một cái cây bắt đầu từ một hộp một nghìn phép điều trị được thử và tách thành hai nhánh. Nhánh trái giữ chín trăm phép điều trị chẳng làm gì; nó tách tiếp thành bốn mươi lăm cái gọi là có ý nghĩa, các báo động giả, và tám trăm năm mươi lăm cái gọi là không có ý nghĩa. Nhánh phải giữ một trăm phép điều trị có tác dụng; nó tách thành tám mươi cái gọi là có ý nghĩa, các phát trúng thật, và hai mươi cái bị bỏ sót. Ở đáy, các kết quả có ý nghĩa tụ lại: tám mươi phát trúng thật và bốn mươi lăm báo động giả, một trăm hai mươi lăm kết quả có ý nghĩa tất cả, trong đó bốn mươi lăm, hơn một phần ba, là sai."}
Một nghìn phép thử với một tỉ lệ nền 1 thật trên 10, một vạch ở $\alpha = 0.05$, và lực 0,8. 900 phép điều trị đã chết cho $0.05 \times 900 = 45$ báo động giả. 100 cái thật cho $0.8 \times 100 = 80$ phát trúng thật. Vậy 125 kết quả vượt vạch, và 45 trong số đó, hơn một phần ba, là sai.
:::

Phép tính đáng được thấy đầy đủ, bởi câu trả lời làm hầu hết mọi người ngạc nhiên.

::: example ex:f4-10-false-share (Bao nhiêu phần các phát trúng là sai?)
Trong 900 phép điều trị đã chết, vạch cho $0.05 \times 900 = 45$ cái lọt qua như báo động giả. Trong 100 phép điều trị thật, lực bắt được $0.8 \times 100 = 80$ và bỏ sót 20. Các kết quả có ý nghĩa đếm được $45 + 80 = 125$, và phần sai là

$$ \frac{45}{125} = 0.36. $$

Vậy 36 trong mỗi 100 kết quả có ý nghĩa là sai, dù mọi phép thử giữ tỉ lệ báo động giả của nó ở 5 phần trăm và lực thì cao. 5 phần trăm là phần các phép điều trị đã chết lọt qua, không phải phần các kết quả có ý nghĩa của bạn là sai. Đó là các câu hỏi khác nhau, và tỉ lệ nền là cái tách chúng ra.
:::

Tỉ lệ nền càng thấp, khoảng cách càng tệ. Nếu chỉ 1 ý tưởng trên 100 là thật, 99 ý tưởng đã chết trên mỗi 100 cho nhiều báo động giả hơn hẳn so với số phát trúng thật mà một ý tưởng thật đơn lẻ cho, và hầu hết các kết quả có ý nghĩa là sai dù bạn giữ vạch trung thành đến đâu. Đây là động cơ đằng sau phát hiện rằng nhiều kết quả công bố không đứng vững [@ioannidis2005]. Không phải các phép thử được chạy sai; mà là một lĩnh vực thử nhiều ý tưởng xa vời sẽ chất đầy các tạp chí của nó bằng báo động giả ngay cả khi mọi phép thử tuân theo quy tắc 0,05. Một kết quả từ một dự đoán có cơ sở vững, nơi tỉ lệ nền cao, đáng được tin hơn cùng một giá trị p từ một cuộc rà mù qua nhiều biến, nơi tỉ lệ nền thấp.

::: pitfall pit:f4-10-base-rate-ignored
"Kết quả có ý nghĩa ở 0,05, nên chỉ có 5 phần trăm cơ hội nó sai." Không. 5 phần trăm là tỉ lệ báo động giả trong các phép điều trị đã chết, không phải phần sai trong các kết quả có ý nghĩa của bạn. Con số thứ hai tùy vào tỉ lệ nền, điều mà giá trị p không thể thấy, và khi tỉ lệ nền thấp nó có thể cao hơn 5 phần trăm nhiều. Một kết quả có ý nghĩa từ một tỉ lệ nền thấp có thể là một báo động giả thường xuyên hơn là không.
:::

Hai thói quen theo đó. Thứ nhất, đừng đọc vạch 0,05 như một bức tường giữa thật và sai. Nó là một vạch trên một thang trượt, và một giá trị p ngay trên nó và một cái ngay dưới nó mang gần như cùng một trọng lượng bằng chứng; cái cắt sắc là một sự tiện lợi, không phải một sự thật của tự nhiên [@wasserstein2016]. Coi 0,049 là một phát hiện và 0,051 là không có gì là một sai lầm mà con số không chống đỡ. Thứ hai, hãy đọc một kết quả có ý nghĩa trong ánh sáng của việc ý tưởng có khả năng là thật đến đâu trước phép thử. Một tuyên bố đáng ngạc nhiên từ một tỉ lệ nền thấp cần hơn một lần vượt vạch; nó cần kết quả lặp lại. Việc lặp lại là cái đẩy phần sai xuống, bởi một báo động giả hiếm khi đánh trúng hai lần ở cùng một chỗ, trong khi một hiệu ứng thật trở lại mỗi lần bạn nhìn [@colquhoun2014].

::: check chk:f4-10-base-rate-count
Hãy chạy một nghìn phép thử với một tỉ lệ nền 1 thật trên 5, một vạch ở $\alpha = 0.05$, và lực 0,8. Tính xem bạn trông đợi bao nhiêu kết quả có ý nghĩa và phần nào trong số đó là sai.
:::

::: check chk:f4-10-raise-base-rate
Hai phòng thí nghiệm mỗi bên báo cáo một kết quả có ý nghĩa ở 0,05. Một bên đã thử một dự đoán từ sinh học đã biết; bên kia đã sàng năm trăm gen mà không có lí do nào trước đó. Hãy nói vì sao hai kết quả không đáng được tin ngang nhau, và gọi tên đại lượng tạo nên khác biệt.
:::
