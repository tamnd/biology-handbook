---
title: Lực của một phép thử
source: content/F4-experiments-and-statistics/15-how-many/01-the-power-of-a-test.md
source_hash: f65310f0
translator: agent:f4-ch15
reviewed_by: ""
---

Quay lại hai phòng thí nghiệm ở phần mở đầu. Cả hai đặt phép thử ở cùng một mức ý nghĩa, nên cả hai chạy cùng một hàng rào chống báo động giả. Vậy mà một phòng tìm ra hiệu ứng thật và một phòng bỏ sót nó. Khác biệt không phải là mức và không phải là hiệu ứng; đó là số con cá. Một phép thử với ít đơn vị có cơ hội nghèo nàn để bắt được một hiệu ứng thật, và một phép thử với nhiều đơn vị có cơ hội tốt. Cơ hội đó là một tính chất của nghiên cứu, và bạn có thể tính nó trước khi thu một con số nào.

Chương 10 đã bày ra hai sai lầm một phép thử có thể mắc, và đáng để giữ chúng cạnh nhau ở đây. Khi cách xử lí không làm gì cả, phép thử vẫn có thể kêu có khác biệt: đó là báo động giả, và tỉ lệ của nó là mức ý nghĩa bạn đặt, cái $\alpha$ bạn kẻ như một vạch trước khi nhìn. Khi cách xử lí làm gì đó, phép thử vẫn có thể giữ im: đó là bỏ sót hiệu ứng. Tỉ lệ của nó có tên riêng, $\beta$, cơ hội mà một hiệu ứng thật có cỡ cho trước lọt qua mà không bị gọi. Sai lầm thứ nhất bạn kiểm soát bằng cách chọn $\alpha$. Sai lầm thứ hai bạn kiểm soát chủ yếu bằng cỡ của nghiên cứu.

Lực của một phép thử là mặt kia của bỏ sót hiệu ứng. Nếu cơ hội bỏ sót một hiệu ứng thật là $\beta$, thì cơ hội bắt được nó là $1 - \beta$.

::: definition def:f4-15-power (Lực của một phép thử)
**Lực thống kê** của một phép thử là cơ hội nó gọi một hiệu ứng thật là có ý nghĩa, khi một hiệu ứng có cỡ nêu ra thật sự có ở đó. Nếu $\beta$ là cơ hội bỏ sót hiệu ứng, lực là $1 - \beta$. Một lực 0,80 nghĩa là một nghiên cứu chạy đi chạy lại nhiều lần, trên một hiệu ứng thật có cỡ đó, sẽ đạt ý nghĩa trong khoảng tám lần trên mười và bỏ sót nó trong hai lần.
:::

Lực không phải một con số cho một phép thử; nó là một con số cho một phép thử đối mặt với một hiệu ứng có cỡ nêu ra, chạy ở một mức nêu ra, với một số đơn vị nêu ra. Đổi bất kì cái nào thì lực đổi. Đây là lí do một lực không kèm cỡ hiệu ứng thì chẳng có nghĩa gì. Một phép thử có lực cao đối với một hiệu ứng lớn và lực thấp đối với một hiệu ứng nhỏ, cùng cách mà một tấm lưới với mắt cố định bắt cá lớn dễ dàng và cá nhỏ hiếm khi.

@fig:f4-15-two-errors vẽ hai sai lầm và lực trên một bức tranh. Nó đặt hai đường cong chuông trên cùng một thang, khoảng cách giữa hai trung bình nhóm mà một nghiên cứu sẽ tìm thấy: một cho thế giới nơi cách xử lí không làm gì, tâm ở không hiệu ứng, và một cho thế giới nơi hiệu ứng thật sự có ở đó, tâm ở hiệu ứng. Mức ý nghĩa kẻ một vạch qua đường cong không hiệu ứng, và diện tích của đường cong đó vượt quá vạch là $\alpha$, báo động giả. Cũng vạch đó rơi lên đường cong hiệu ứng. Phần của đường cong hiệu ứng ở phía im lặng của vạch là $\beta$, bỏ sót hiệu ứng, và phần ở phía bên kia là lực, $1 - \beta$. Bức tranh chỉ vẽ một vạch cho giản dị. Một phép thử hai phía đặt một nửa $\alpha$ ở mỗi đuôi, với một vạch thứ hai ở xa bên trái, cái mà một hiệu ứng thật ở bên phải hầu như không bao giờ vượt qua. Hai đường cong chồng nhau, và đó là cả cái rắc rối: một kết quả đơn lẻ không thể nói chắc nó đến từ thế giới nào.

::: figure fig:f4-15-two-errors {fig=f4-15-two-errors width=0.9 alt="Hai đường cong chuông chồng nhau trên một thang ngang không có số, là khoảng cách giữa hai trung bình nhóm. Đường cong bên trái ghi không hiệu ứng và đường cong bên phải ghi có hiệu ứng thật. Một vạch dọc, ghi vạch bạn kẻ, đứng giữa hai tâm. Cái đuôi phải nhỏ của đường cong không hiệu ứng vượt quá vạch được tô và ghi alpha, báo động giả. Phần của đường cong hiệu ứng ở bên trái vạch được tô xám và ghi beta, bỏ sót. Phần lớn hơn của đường cong hiệu ứng ở bên phải vạch được tô bằng màu nhấn và ghi lực, một trừ beta. Một ghi chú viết dịch vạch sang phải thì alpha nhỏ đi nhưng beta lớn lên."}
Hai thế giới và một vạch. Đường cong bên trái là không hiệu ứng, đường cong bên phải là một hiệu ứng thật. Ngưỡng cắt đặt bởi $\alpha$ chia mỗi đường cong. Báo động giả $\alpha$ là đường cong không hiệu ứng vượt quá vạch; bỏ sót hiệu ứng $\beta$ là đường cong hiệu ứng chưa tới vạch; lực $1 - \beta$ là đường cong hiệu ứng vượt quá vạch. Bất cứ điều gì kéo hai đường cong ra xa nhau hoặc làm chúng hẹp hơn đều dịch nhiều phần của đường cong hiệu ứng qua vạch và nâng lực.
:::

Bức tranh cho thấy ba tay nắm lên lực. Hai đường cong dịch ra xa nhau khi hiệu ứng lớn hơn, nên một hiệu ứng lớn hơn thì dễ bắt hơn. Hai đường cong hẹp lại khi mẫu lớn hơn, vì độ trải của một trung bình là sai số chuẩn của Chương 8, cái giảm theo căn của cỡ mẫu, nên nhiều đơn vị hơn làm sắc cả hai đường cong và thu hẹp chỗ chồng của chúng. Vạch dịch vào cùng chúng, vì nó đứng cách không hiệu ứng một số sai số chuẩn cố định. Vạch cũng dịch khi bạn đổi $\alpha$: một mức chặt hơn đẩy vạch sang phải, cái này cắt báo động giả nhưng trao nhiều phần của đường cong hiệu ứng cho phía bỏ sót hiệu ứng, hạ lực. Ba thứ này, hiệu ứng, cỡ mẫu và mức, là ba trong bốn đại lượng mà chương buộc với nhau.

::: example ex:f4-15-power-meaning (Một lực 0,80 mua được gì)
Một thử nghiệm được lên kế hoạch sao cho, nếu thức ăn thật sự nâng khối lượng trung bình lên lượng mà các nhà sinh học quan tâm, phép thử có lực 0,80. Hãy đọc đó như một lời hứa về chặng dài: nếu cùng thử nghiệm đó lặp lại trên hiệu ứng thật đó, khoảng 80 trong 100 lần chạy sẽ trả về có ý nghĩa và khoảng 20 trong 100 sẽ bỏ sót hiệu ứng và báo cáo không có gì. Một lực 0,80 là một mục tiêu thường gặp, vì nó cân bằng một cơ hội thành công công bằng với cái giá của số đơn vị cần để đẩy nó cao hơn.
:::

::: check chk:f4-15-power-beta
Một nghiên cứu có lực 0,60 đối với hiệu ứng nó được dựng để phát hiện. $\beta$, cơ hội nó bỏ sót hiệu ứng đó, là bao nhiêu? Nói trong một câu liệu 0,60 có phải là một lực dễ chịu cho một nghiên cứu mà bạn chỉ có một lần để chạy hay không.
:::

Vậy lực là cơ hội thành công của một nghiên cứu đối với một hiệu ứng đã gọi tên. Để ghim nó lại bạn phải nói trước hiệu ứng bạn đang săn lớn thế nào, và nói theo cách mang được qua các nghiên cứu đo những thứ khác nhau. Thước đo đó là cỡ hiệu ứng, và đó là mục kế tiếp.
