---
title: Lời giải
source: content/F4-experiments-and-statistics/15-how-many/solutions.md
source_hash: 55dc8e1e
translator: agent:f4-ch15
reviewed_by: ""
---

## Bạn đã sẵn sàng chưa?

::: answer chk:f4-15-ready
1. Sai số chuẩn của một trung bình là độ lệch chuẩn của dữ liệu chia cho căn của cỡ mẫu, $s / \sqrt{n}$. Nó giảm khi mẫu lớn lên, theo căn của cỡ mẫu.
2. Một báo động giả là gọi có khác biệt khi cách xử lí không làm gì cả. Tỉ lệ của nó là mức ý nghĩa $\alpha$, cái vạch bạn kẻ trước khi nhìn.
3. Bỏ sót hiệu ứng, hay sai lầm loại II: cách xử lí thật sự làm gì đó, nhưng phép thử gọi kết quả là không có ý nghĩa.
4. Phép thử t cân khoảng cách giữa hai trung bình với sai số chuẩn của khoảng cách đó.
5. $\qty{2}{g} / \qty{4}{g} = 0.5$, nên hai trung bình cách nhau nửa độ lệch chuẩn.
:::

## Tự kiểm

::: answer chk:f4-15-power-beta
Một lực 0,60 nghĩa là $\beta = 1 - 0.60 = 0.40$, nên nghiên cứu bỏ sót hiệu ứng chừng bốn lần trên mười. Với một nghiên cứu bạn chỉ chạy được một lần, 0,60 là không dễ chịu, vì hai trên năm lần chạy sẽ bỏ sót một hiệu ứng có ở đó.
:::

::: answer chk:f4-15-standardise
Cỡ hiệu ứng là $4 / 8 = 0.5$ độ lệch chuẩn, một hiệu ứng trung bình theo hướng dẫn thô.
:::

::: answer chk:f4-15-direction
Những tay nắm duy nhất lên lực là cỡ hiệu ứng, cỡ mẫu và mức ý nghĩa. Đồng nghiệp đã cố định cả ba: cỡ hiệu ứng được đặt bởi sinh học, cỡ mẫu không thể tăng, và mức sẽ không nới. Với ba cái đó cố định, đại lượng thứ tư, lực, đã định rồi, nên không còn đòn bẩy nào để nâng nó. Lối ra duy nhất là rốt cuộc vẫn đổi cỡ hiệu ứng: một phép đo cẩn thận hơn, hay một thiết kế ghép cặp như ở Chương 11, cắt bớt độ trải, và cùng khác biệt thật đó khi ấy cho một cỡ hiệu ứng lớn hơn.
:::

::: answer chk:f4-15-read-curve
Ở một nhóm 20 lực chừng 0,35, và ở một nhóm 100 nó chừng 0,94. Bước nhảy từ 20 lên 40 lớn hơn bước nhảy từ 100 lên 120 vì đường cong còn dốc giữa 20 và 40 và gần như phẳng sau 100: một khi lực đã gần một, đơn vị thêm chẳng thêm được mấy.
:::

::: answer chk:f4-15-recompute
Với $\delta = 0.33$, quy tắc cho $n = 16 / 0.33^2 = 16 / 0.109 = 147$ cây trong mỗi nhóm, cái bạn sẽ làm tròn lên chừng 150.
:::

## Nhớ lại

::: answer chk:f4-15-recall
1. Lực là cơ hội một phép thử gọi một hiệu ứng thật là có ý nghĩa khi một hiệu ứng có cỡ nêu ra thật sự có ở đó. Nó là một trừ cơ hội bỏ sót hiệu ứng, $1 - \beta$.
2. Vì một phép thử có lực cao đối với một hiệu ứng lớn và lực thấp đối với một hiệu ứng nhỏ, nên một lực không kèm cỡ hiệu ứng thì không có giá trị cố định.
3. Cỡ hiệu ứng là khác biệt thật giữa các trung bình theo đơn vị độ trải. Bạn chia cho độ trải vì một hiệu ứng chỉ dễ phát hiện khi nó lớn bên cạnh nhiễu mà nó phải nổi lên trên.
4. Bốn cái là cỡ hiệu ứng, cỡ mẫu, mức ý nghĩa và lực. Tăng cỡ mẫu nâng lực; làm mức chặt hơn hạ lực.
5. Một nghiên cứu thiếu lực là một nghiên cứu có cơ hội nhỏ để bắt được hiệu ứng nó tìm. Một kết quả không có ý nghĩa từ nó là bằng chứng yếu, vì nghiên cứu hẳn đã giữ im dù hiệu ứng có thật hay không.
6. Giảm một nửa cỡ hiệu ứng bạn muốn phát hiện nhân số đơn vị cần lên bốn lần, vì cỡ mẫu lớn lên theo bình phương của một trên cỡ hiệu ứng.
:::

## Bài tập

::: answer exr:f4-15-power-to-beta
1. $\beta = 1 - 0.80 = 0.20$. 2. $\beta = 1 - 0.50 = 0.50$, nên một lần bỏ sót cũng dễ xảy ra như một lần bắt được. 3. lực $= 1 - 0.35 = 0.65$.
:::

::: solution exr:f4-15-power-to-beta
Lực và $\beta$ cộng thành một, vì phép thử hoặc bắt được một hiệu ứng thật hoặc bỏ sót nó. Nên một lực 0,80 cho $\beta = 0.20$, một lực 0,50 cho $\beta = 0.50$, tức là một lần tung đồng xu, và $\beta = 0.35$ cho một lực $1 - 0.35 = 0.65$.
:::

::: answer exr:f4-15-standardise
1. $6 / 12 = 0.5$. 2. $3 / 2 = 1.5$. 3. Hiệu ứng thứ nhất, 0,5, khó phát hiện hơn, vì nó nhỏ hơn bên cạnh độ trải của nó.
:::

::: solution exr:f4-15-standardise
Cỡ hiệu ứng là khác biệt chia cho độ lệch chuẩn. Cái thứ nhất là $\qty{6}{g} / \qty{12}{g} = 0.5$ và cái thứ hai là $\qty{3}{mm} / \qty{2}{mm} = 1.5$. Cỡ hiệu ứng nhỏ hơn, 0,5, là cái khó phát hiện hơn, vì khoảng cách nhỏ bên cạnh độ trải, nên nó cần một mẫu lớn hơn để lộ ra.
:::

::: answer exr:f4-15-rule-of-16
1. $16 / 0.8^2 = 16 / 0.64 = 25$. 2. $16 / 0.4^2 = 16 / 0.16 = 100$. 3. $16 / 0.2^2 = 16 / 0.04 = 400$.
:::

::: solution exr:f4-15-rule-of-16
Đặt mỗi cỡ hiệu ứng vào $n = 16 / \delta^2$. Với 0,8, $0.8^2 = 0.64$ và $16 / 0.64 = 25$. Với 0,4, $0.4^2 = 0.16$ và $16 / 0.16 = 100$. Với 0,2, $0.2^2 = 0.04$ và $16 / 0.04 = 400$. Mỗi lần giảm một nửa cỡ hiệu ứng nhân mẫu lên bốn lần.
:::

::: answer exr:f4-15-why-standardise
1. Vì một hiệu ứng dễ phát hiện đến đâu phụ thuộc vào độ trải cũng như vào độ dịch, và hai cách xử lí có thể tác động lên các đại lượng có độ trải khác nhau. 2. Độ lệch chuẩn của mỗi phép đo. 3. Cỡ hiệu ứng.
:::

::: solution exr:f4-15-why-standardise
Một độ dịch 5 đơn vị trên một đại lượng tản chừng 50 đơn vị là một cỡ hiệu ứng 0,1, còn một độ dịch 2 đơn vị trên một đại lượng tản chừng 1 đơn vị là một cỡ hiệu ứng 2, dễ phát hiện hơn nhiều trong một nghiên cứu cùng cỡ. Nên độ dịch thô không phân định được cái nào dễ hơn; bạn cần độ lệch chuẩn của mỗi cái, và đại lượng phân định nó là cỡ hiệu ứng, độ dịch theo đơn vị độ trải.
:::

::: answer exr:f4-15-direction
1. Lực lên. 2. Lực xuống. 3. Lực lên.
:::

::: solution exr:f4-15-direction
Một mẫu lớn hơn làm hẹp hai đường cong, nên nhiều phần của đường cong hiệu ứng rơi qua vạch và lực lên. Một mức chặt hơn dịch vạch ra ngoài, cái này trao nhiều phần của đường cong hiệu ứng cho phía bỏ sót hiệu ứng, nên lực xuống. Một hiệu ứng thật lớn hơn kéo hai đường cong ra xa nhau, nên lực lên.
:::

::: answer exr:f4-15-read-curve
1. Chừng 0,2. 2. Chừng 64 trong mỗi nhóm. 3. Lực không thể vượt một, và sai số chuẩn chỉ giảm theo căn của cỡ mẫu, nên mỗi đơn vị thêm làm sắc các trung bình ít hơn đơn vị trước nó.
:::

::: solution exr:f4-15-read-curve
Ở một nhóm 10 đường cong ngồi thấp, ở một lực chừng 0,2, nên nghiên cứu sẽ bỏ sót hiệu ứng bốn lần trên năm. Đường cong cắt qua mục tiêu 0,80 ở một nhóm chừng 64. Nó phẳng dần vì hai lí do. Độ trải của một trung bình chỉ co lại theo căn của cỡ mẫu, nên mỗi đơn vị về sau làm sắc các trung bình ít hơn. Và lực là một cơ hội, nên nó không thể vượt một: khi gần như cả đường cong hiệu ứng đã qua vạch, chẳng còn mấy để được thêm.
:::

::: answer exr:f4-15-plan-two-group
1. $\delta = \qty{3}{g} / \qty{6}{g} = 0.5$. 2. $n = 16 / 0.25 = 64$ trong mỗi nhóm. 3. Tổng $2 \times 64 = 128$. Để giữ 64 sau khi mất một phần mười, hãy bắt đầu với $64 / 0.9 = 71.1$, nên 72 trong mỗi nhóm và 144 tất cả.
:::

::: solution exr:f4-15-plan-two-group
Cỡ hiệu ứng là khác biệt đáng giá chia cho độ trải, $\qty{3}{g} / \qty{6}{g} = 0.5$. Quy tắc mười sáu cho $n = 16 / 0.5^2 = 16 / 0.25 = 64$ trong mỗi nhóm, nên 128 đơn vị tất cả. Nếu một trên mười đơn vị bị mất thì chín trên mười ở lại, nên bạn cần $0.9$ của số ban đầu ít nhất bằng 64. Điều đó cho $64 / 0.9 = 71.1$, làm tròn lên thành 72 trong mỗi nhóm, 144 tất cả. Thêm một phần mười vào 64 chỉ cho 71, và chín phần mười của 71 là 63,9, hơi thiếu.
:::

::: answer exr:f4-15-square-law
1. $256$ trong mỗi nhóm. 2. $16$ trong mỗi nhóm. 3. Cỡ mẫu lớn lên theo bình phương của một trên cỡ hiệu ứng.
:::

::: solution exr:f4-15-square-law
Một cỡ hiệu ứng 0,25 là một nửa của 0,5, và mẫu lớn lên theo một trên bình phương của cỡ hiệu ứng, nên nó cần $4 \times 64 = 256$ trong mỗi nhóm. Một cỡ hiệu ứng 1,0 gấp đôi 0,5, nên nó cần $64 / 4 = 16$ trong mỗi nhóm. Mối buộc là $n$ tỉ lệ với $1 / \delta^2$.
:::

::: answer exr:f4-15-solve-for-delta
1. $\delta = \sqrt{16 / 25} = \sqrt{0.64} = 0.8$. 2. $\delta = \sqrt{16 / 100} = \sqrt{0.16} = 0.4$. 3. Nó nên thu thêm đơn vị, chấp nhận một lực thấp hơn, hoặc không chạy nghiên cứu.
:::

::: solution exr:f4-15-solve-for-delta
Chuyển vế $n = 16 / \delta^2$ cho $\delta = \sqrt{16 / n}$. Với 25 trong mỗi nhóm, $\delta = \sqrt{0.64} = 0.8$, nên phòng thí nghiệm chỉ có thể phát hiện một hiệu ứng lớn. Với 100 trong mỗi nhóm, $\delta = \sqrt{0.16} = 0.4$, một hiệu ứng nhỏ hơn. Nếu hiệu ứng nó quan tâm nhỏ hơn 0,8 thì 25 trong mỗi nhóm để lại quá ít lực, nên nó phải thu thêm đơn vị, bằng lòng với một lực thấp hơn, hoặc quyết rằng nghiên cứu không đáng chạy.
:::

::: answer exr:f4-15-interpret-null
1. Đọc "không có ý nghĩa" thành "không có hiệu ứng", cái lẫn lộn việc thiếu bằng chứng với bằng chứng về sự không có. 2. Với 6 người trong mỗi nhóm lực đối với một hiệu ứng khiêm tốn thì nhỏ, nên không có khác biệt có ý nghĩa là kết cục dễ xảy ra dù thuốc có tác dụng hay không. 3. Cỡ hiệu ứng với khoảng tin cậy của nó, và lực mà thử nghiệm có đối với hiệu ứng đáng tìm nhỏ nhất, để người đọc thấy những hiệu ứng nào vẫn còn hợp với dữ liệu.
:::

::: solution exr:f4-15-interpret-null
Một thử nghiệm 6 người trong mỗi nhóm có lực chỉ chừng 0,1 đối với một hiệu ứng trung bình 0,5, nên một kết quả không có ý nghĩa là kết cục dễ xảy ra dù thuốc có tác dụng hay không, và nó nói rất ít về điều nào là đúng. Kết luận rằng thuốc không có tác dụng là coi một nghiên cứu thiếu lực im lặng như bằng chứng cho việc không có hiệu ứng, và đó là sự lẫn lộn việc thiếu bằng chứng với bằng chứng về sự không có. Các tác giả nên báo cáo hiệu ứng ước lượng với một khoảng tin cậy, cái sẽ cho thấy một dải rộng các hiệu ứng vẫn còn hợp với dữ liệu của họ, và nêu lực mà thử nghiệm có đối với hiệu ứng đáng tìm nhỏ nhất.
:::

::: answer exr:f4-15-target-power
1. Nó nâng số đơn vị cần. 2. Một thử nghiệm của một cách điều trị cho một bệnh nặng, hay một sàng lọc an toàn mà bỏ sót một tác hại thật thì tốn kém. 3. Một lực bằng 1 sẽ cần một nguồn đơn vị vô tận, vì luôn còn lại một cơ hội bỏ sót nào đó.
:::

::: solution exr:f4-15-target-power
Nâng lực mục tiêu dịch đích lên cao hơn trên đường cong lực, cái này cần một mẫu lớn hơn, nên số cần tăng lên, chừng một phần ba: số 16 của quy tắc thành chừng 21. Mục tiêu cao hơn đáng với cái giá của nó ở nơi một lần bỏ sót là nghiêm trọng, như một thử nghiệm cho một bệnh nguy hiểm hay một sàng lọc cho một tác dụng phụ có hại. Không nghiên cứu nào nhắm một lực bằng 1, vì hai đường cong luôn chồng nhau, nên không mẫu hữu hạn nào xóa hẳn cơ hội bỏ sót.
:::

::: answer exr:f4-15-pilot
1. Một nghiên cứu thí điểm nhỏ, hay dữ liệu đã công bố về cùng phép đo. 2. Lực thật rơi xuống dưới lực đã lên kế hoạch, nên nghiên cứu thiếu lực. 3. Một nghiên cứu thí điểm cho một ước lượng rẻ của độ trải và kiểm quy trình trước khi nhiều đơn vị được đưa vào.
:::

::: solution exr:f4-15-pilot
Bạn có thể đặt một con số cho độ trải từ một nghiên cứu thí điểm nhỏ của riêng bạn, hay từ dữ liệu cũ hoặc đã công bố về cùng phép đo. Nếu độ trải thật lớn hơn giá trị bạn đã dùng để lên kế hoạch, sai số chuẩn lớn hơn, cỡ hiệu ứng trên thực tế nhỏ hơn, và lực thật rơi xuống dưới mục tiêu. Một nghiên cứu thí điểm nhỏ là một bước đầu hợp lí, vì nó ước lượng độ trải và làm lộ các lỗi trong phương pháp với cái giá thấp trước thử nghiệm đầy đủ.
:::

::: hint exr:f4-15-derive-square
Đặt $c\delta$ vào chỗ của $\delta$ trong $n = 16 / \delta^2$ và kéo thừa số $c$ ra khỏi bình phương. Rồi đặt $c = 1/2$ và xem điều gì xảy ra với $n$.
:::

::: answer exr:f4-15-derive-square
Thay $\delta$ bằng $c\delta$ cho $n' = 16 / (c\delta)^2 = (16 / \delta^2) / c^2 = n / c^2$. Với $c = 1/2$, $n' = n / (1/4) = 4n$, nên giảm một nửa cỡ hiệu ứng nhân mẫu lên bốn lần. Nói bằng lời, một hiệu ứng nhỏ hơn phải nổi lên trên cùng độ trải, cái này cần một trung bình sắc hơn, và sai số chuẩn chỉ giảm theo căn của mẫu, nên mẫu phải lớn lên theo bình phương của một trên cỡ hiệu ứng.
:::

::: hint exr:f4-15-design-trial
Bốn cái phải định là mức ý nghĩa, lực mục tiêu, cỡ hiệu ứng và cỡ mẫu. Cố định mức ở năm trên một trăm và lực ở 0,80 theo quy ước, lấy cỡ hiệu ứng từ khác biệt đáng giá chia cho độ trải, rồi giải ra cỡ mẫu bằng quy tắc mười sáu.
:::

::: answer exr:f4-15-design-trial
Một câu trả lời tốt cố định mức ý nghĩa ở năm trên một trăm và lực mục tiêu ở 0,80 theo quy ước, đặt cỡ hiệu ứng từ cái nâng khối lượng đáng giá nhỏ nhất chia cho độ trải, và giải ra cỡ mẫu. Với một cái nâng \qty{40}{g} so với một độ lệch chuẩn \qty{80}{g} cỡ hiệu ứng là $40 / 80 = 0.5$, nên quy tắc cho $n = 16 / 0.25 = 64$ con gà trong mỗi nhóm. Nó báo cáo cả phép tính trong kế hoạch, trước thử nghiệm, để số gà được biện minh từ trước và không thể được chọn cho hợp với kết quả.
:::

::: hint exr:f4-15-critique
Tìm cỡ các nhóm, rồi dùng $\delta = \sqrt{16 / n}$ để thấy hiệu ứng nhỏ nhất mà nghiên cứu có thể bắt ở một lực 0,80. Nếu hiệu ứng đó lớn hơn cái mà nghiên cứu hi vọng tìm ra, nghiên cứu chưa bao giờ có một cơ hội công bằng.
:::

::: answer exr:f4-15-critique
Một phê bình mạnh đọc ra cỡ các nhóm, dùng $\delta = \sqrt{16 / n}$ để tìm hiệu ứng nhỏ nhất mà nghiên cứu có thể phát hiện ở một lực 0,80, và so nó với hiệu ứng mà nghiên cứu đặt ra để tìm. Nếu hiệu ứng phát hiện được là cái lớn hơn, nghiên cứu thiếu lực và sự im lặng của nó không phải bằng chứng cho việc không có hiệu ứng. Bản viết lại nêu cỡ hiệu ứng với một khoảng tin cậy, ghi nhận lực thấp, và chỉ kết luận rằng nghiên cứu không phân định được câu hỏi, không phải rằng hiệu ứng không có.
:::

::: hint exr:f4-15-own-estimate
Làm vài phép đo thử để phán đoán độ trải, gọi tên khác biệt nhỏ nhất có ý nghĩa với bạn, chia để có cỡ hiệu ứng, và đặt nó vào $n = 16 / \delta^2$. Rồi hỏi ngần ấy đơn vị có trong tầm với của bạn không.
:::

::: answer exr:f4-15-own-estimate
Một câu trả lời tốt gọi tên một khác biệt đáng giá nhỏ nhất, ước lượng độ trải từ vài phép đo thử, chia để có cỡ hiệu ứng, và dùng $n = 16 / \delta^2$ để tìm số cần trong mỗi nhóm. Rồi nó cân con số đó với cái người đọc có thể thu được, và nếu nó ngoài tầm với, dùng $\delta = \sqrt{16 / n}$ với nhóm lớn nhất có thể làm được để nêu hiệu ứng nhỏ nhất mà nghiên cứu có thể phát hiện thay vào đó.
:::
