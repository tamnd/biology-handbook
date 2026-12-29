---
title: Thử sự suy giảm trên giấy log
source: content/F5-mathematical-models-in-biology/03-rates-of-change/04-testing-decay-on-log-paper.md
source_hash: "7f778b31"
translator: agent:f5-ch03
reviewed_by: ""
---

Rượu và caffeine thường nằm trên cùng một bàn, và rốt cuộc cả hai đều rời khỏi máu. Chúng có ra đi theo cùng một định luật không? Bạn cần một phép thử mà ở đó định luật sai trông thấy là sai.

## Phần bằng nhau hay lượng bằng nhau

Hãy so hai quy luật với những con số bịa ra. Cả hai bắt đầu từ 8 đơn vị. Theo quy luật thứ nhất, cứ hai giờ thì một nửa lượng đang có mất đi. Theo quy luật thứ hai, cứ hai giờ thì mất hai đơn vị, dù đang có bao nhiêu.

| Giờ | 0 | 2 | 4 | 6 | 8 |
|---|---|---|---|---|---|
| Phần bằng nhau | 8 | 4 | 2 | 1 | 0,5 |
| Lượng bằng nhau | 8 | 6 | 4 | 2 | 0 |

Ở hàng thứ nhất, mỗi bước chia cho cùng một số; ở hàng thứ hai, mỗi bước trừ đi cùng một số. Tốc độ thay đổi là $-g\,c$ ở hàng thứ nhất và $-m$ ở hàng thứ hai.

Bây giờ hãy dùng bước 3 của phép suy ra ở @sec:caffeine-fades-in-equal-shares. Theo quy luật phần bằng nhau, $\ln(c/c_0) = -g\,t$. Đây là một đường thẳng theo $t$ với độ dốc $-g$. Vậy hãy vẽ logarit của nồng độ theo thời gian, hoặc dùng giấy có trục đứng chia theo logarit. Trên giấy ấy, phần bằng nhau cho một đường thẳng, còn lượng bằng nhau cho một đường cong xuống (@fig:f5-03-two-rules). Trên giấy thường thì ngược lại.

::: figure fig:f5-03-two-rules {fig=f5-03-two-rules width=1 alt="Hai đồ thị của cùng những con số bịa theo giờ. Hình a, trục thường: quy luật lượng bằng nhau là một đường thẳng đứt nét đi từ 8 lúc đầu tới 0 sau 8 giờ; quy luật phần bằng nhau là một đường cong liền đi qua 8, 4, 2, 1 và 0,5 và thoải dần. Hình b, trục logarit: quy luật phần bằng nhau là một đường thẳng liền; quy luật lượng bằng nhau là một đường cong đứt nét cong xuống và rơi khỏi đồ thị ở gần 8 giờ."}
Hai quy luật trên hai loại giấy, với những con số bịa ra. (a) Trên trục thường, lượng bằng nhau cho đường thẳng. (b) Trên trục logarit, phần bằng nhau cho đường thẳng.
:::

::: example ex:f5-03-read-the-slope (Đọc tốc độ từ hai điểm)
Trên giấy logarit, các nồng độ của một chất nằm trên một đường thẳng. Bạn đọc được $c_1 = \qty{3.0}{mg/L}$ tại $t_1 = \qty{2.0}{h}$ và $c_2 = \qty{1.0}{mg/L}$ tại $t_2 = \qty{8.0}{h}$. Tốc độ là độ giảm của logarit chia cho thời gian giữa hai điểm:
$$ g = \frac{\ln (c_1 / c_2)}{t_2 - t_1} = \qty{0.183}{1/h}. $$
Thời gian bán huỷ là $t_{1/2} = \ln 2/g = \qty{3.79}{h}$.

*Kiểm tra.* Sáu giờ dài hơn một lần rưỡi thời gian bán huỷ một chút. Một lần đưa 3,0 xuống 1,5, hai lần đưa xuống 0,75, và 1,0 nằm ở giữa.
:::

## Phép thử thứ hai: đổi giá trị ban đầu

Định luật phần bằng nhau còn đưa ra một dự đoán khác. Trong @eq:f5-03-decay-solution, giá trị ban đầu gấp đôi làm mọi giá trị về sau gấp đôi. Vậy hãy lấy những đường cong có giá trị ban đầu khác nhau rồi chia mỗi đường cho giá trị ban đầu của nó. Chúng phải trùng lên nhau. Theo quy luật lượng bằng nhau thì không: giá trị ban đầu gấp đôi cần thời gian gấp đôi.

::: evidence ev:f5-03-caffeine-scales (Cơ thể có loại caffeine theo những phần bằng nhau không?)
*Câu hỏi.* Tốc độ mất của caffeine có như nhau cho mọi phân tử, dù trong máu đang có bao nhiêu không?

*Phương pháp.* R. Newton và các đồng sự cho sáu người tình nguyện khoẻ mạnh dùng caffeine, vào những ngày khác nhau, với bốn lượng khác nhau. Lượng lớn nhất gấp 15 lần lượng nhỏ nhất. Họ đo nồng độ trong huyết tương và trong nước bọt theo thời gian [@newton1981].

*Đối chứng.* Mỗi người được so với chính người ấy ở một lượng khác.

*Kết quả.* Khi chia mỗi đường cong cho lượng của nó, các đường nằm trùng lên nhau. Các tác giả kết luận rằng trong khoảng này cơ thể xử lí caffeine theo những phần bằng nhau.

*Loại trừ.* Trong khoảng này, sự mất theo lượng bằng nhau bị loại trừ. Nếu đúng như vậy, lượng lớn đã phải ở lại lâu gấp nhiều lần lượng nhỏ.

*Còn bỏ ngỏ.* Sự khớp không hoàn hảo. Tốc độ mất trung bình đi từ 0,163 mỗi giờ ở lượng nhỏ nhất xuống 0,098 mỗi giờ ở lượng lớn nhất. Vậy một con số $g$ duy nhất là một mô tả ban đầu tốt, chứ chưa phải toàn bộ sự thật.
:::

Rượu là trường hợp ngược lại. Enzyme phân giải nó đã đầy chỗ chỉ sau một lượng nhỏ, và từ đó nó chạy hết tốc lực, dù còn nhiều hay ít phân tử đang chờ. Ở phần lớn mọi người, nồng độ giảm 10 tới 20 miligam trong 100 mililít mỗi giờ, giờ nào cũng gần như một lượng ấy. Chỉ tới cuối, dưới khoảng 20 miligam trong 100 mililít, sự giảm mới chuyển sang phần bằng nhau [@jones2010]. Chương 6, Liên kết và enzyme, có một phương trình chứa được cả hai đầu và khúc cong ở giữa.

## Điều mà một đường thẳng không chứng minh

Một đường thẳng trên giấy logarit nói rằng sự giảm đi theo phần bằng nhau trong khoảng thời gian mà bạn đã đo. Nó không nói vì sao.

Một đường không thẳng thì chỉ cho bạn chỗ câu chuyện còn quá đơn giản. Nếu những điểm đầu nằm dưới đường thẳng, chất ấy lúc đó vẫn còn đang đi vào. Nếu đường lúc đầu dốc rồi về sau thoải hơn, có lẽ chất ấy nằm ở hai nơi. Khi đó bạn vẽ hai ô. Và đừng tin những điểm cuối quá: khi chỉ còn lại một ít, một sai số nhỏ của dụng cụ đã nhảy ra xa khỏi đường.

::: check chk:f5-03-which-paper
Có người đưa cho bạn xem một đường thẳng đi xuống trên giấy thường. Đây là sự giảm theo phần bằng nhau hay theo lượng bằng nhau? Trên giấy logarit, đường ấy sẽ trông ra sao?
:::
