---
title: Căn bậc hai của thời gian
source: content/F1-biology-by-the-numbers/08-the-slow-walk/02-the-square-root-of-time.md
source_hash: 3587e826
translator: agent:f1-ch08
reviewed_by: ""
---

Không ai đếm các bước của một phân tử. Các bước quá nhiều và quá nhanh. Ta nhìn một đám mây lan ra và ta đọc một chiếc đồng hồ. Vậy ta phải biến số bước thành một thời gian. Nếu mỗi bước chiếm một mẩu thời gian cố định, thì số bước tăng theo kịp thời gian: chờ lâu gấp đôi thì phân tử bước số bước gấp đôi. Dịch chuyển bình phương trung bình tăng theo số bước, từ mục trước, nên nó cũng tăng theo kịp thời gian.

Một con số định đoạt tốc độ nhanh đến đâu. Hãy gọi nó là $D$, [[diffusion-coefficient>]] của phân tử trong môi trường quanh nó. Với một cuộc đi dọc theo một đường thẳng, định luật là

$$ \langle x^2\rangle = 2Dt. $$

Hãy đọc nó đơn giản. Dịch chuyển bình phương trung bình sau một thời gian $t$ bằng $2D$ nhân thời gian ấy. Gấp đôi thời gian thì bạn gấp đôi bình phương trung bình. Đơn vị của $D$ phải là một diện tích cho mỗi giây, để vế phải ra một diện tích, cùng loại với $\langle x^2\rangle$ ở vế trái. Trong ba chiều phân tử lan ra theo ba hướng cùng một lúc, và bình phương trung bình lớn gấp ba lần, nhưng sự tăng vẫn theo kịp thời gian. Mục tiếp theo cho kích thước của $D$; ở đây ta đọc định luật này làm gì với khoảng cách.

Bình phương trung bình tăng theo kịp thời gian, nên đồ thị của nó theo thời gian là một đường thẳng qua điểm xuất phát, như @fig:f1-08-root-t cho thấy. Khoảng cách điển hình là căn bậc hai của bình phương trung bình, và một căn bậc hai không đi lên theo đường thẳng. Nó uốn gập. Mỗi lát khoảng cách mới tốn nhiều thời gian hơn lát trước nó.

::: figure fig:f1-08-root-t {fig=f1-08-root-t width=0.8 alt="Hai khung chia nhau một trục ngang là thời gian. Khung trên vẽ dịch chuyển bình phương trung bình theo thời gian thành một đường thẳng đi lên từ gốc, với độ dốc ghi là 2D. Khung dưới vẽ khoảng cách điển hình, căn bậc hai của bình phương trung bình, theo cùng thời gian ấy; nó lên nhanh lúc đầu rồi uốn gập và dần phẳng, nên đạt tới khoảng cách gấp đôi thì tốn thời gian gấp bốn lần. Một ghi chú viết: bình phương trung bình thì thẳng, khoảng cách thì gập."}
Dịch chuyển bình phương trung bình đi lên theo một đường thẳng với thời gian, với độ dốc $2D$ (trên). Khoảng cách điển hình, căn bậc hai của nó, uốn gập (dưới): đạt tới xa gấp đôi thì tốn thời gian gấp bốn lần. Đường thẳng là định luật đơn giản; chỗ gập là cái giá nó bắt bạn trả.
:::

Đặt một con số vào đó thì chỗ gập cắn đau.

::: example ex:f1-08-root-t (Bao xa trong một giây, và trong một trăm giây?)
Một phân tử nhỏ trong nước có $D \approx \qty{1000}{\micro m^2/s}$ (@sec:the-diffusion-coefficient). Sau một thời gian \qty{1}{s} dịch chuyển bình phương trung bình dọc theo một hướng là
$$ \langle x^2\rangle = 2Dt = 2 \times \qty{1000}{\micro m^2/s} \times \qty{1}{s} = \qty{2000}{\micro m^2}. $$
Khoảng cách điển hình là căn bậc hai của nó, khoảng \qty{45}{\micro m}, nhỏ hơn bề rộng của một sợi tóc người một chút. Sau \qty{100}{s}, lâu gấp một trăm lần, bình phương trung bình lớn gấp một trăm lần, \qty{2e5}{\micro m^2}, và căn bậc hai của nó là khoảng \qty{450}{\micro m}. Chờ gấp trăm lần chỉ mua được khoảng cách gấp mười lần.
:::

Đây là vì sao cuộc đi thấy chậm khi nó phải đi xa. Qua bề rộng của một tế bào thì căn bậc hai tử tế: một thời gian ngắn đưa phân tử vượt hẳn sang bờ kia. Qua bề rộng của một ngón tay thì nó tàn nhẫn: phân tử sẽ lang thang hàng giờ. Cùng cuộc đi, cùng phân tử, cùng định luật. Chỉ khoảng cách thay đổi, và khoảng cách đi vào như một bình phương.

::: check chk:f1-08-double-time
Dịch chuyển bình phương trung bình của một phân tử sau một giây là một giá trị nào đó. Nó là bao nhiêu sau hai giây, và sau bốn giây? *Khoảng cách điển hình* tăng theo hệ số nào giữa một giây và bốn giây?
:::

::: check chk:f1-08-straight-and-bent
Đồ thị của dịch chuyển bình phương trung bình theo thời gian là một đường thẳng, nhưng đồ thị của khoảng cách điển hình theo thời gian uốn gập. Làm sao cả hai có thể đến từ cùng một cuộc đi?
:::
