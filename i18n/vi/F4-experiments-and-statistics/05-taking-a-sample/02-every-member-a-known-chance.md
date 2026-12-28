---
title: Mỗi thành viên một cơ hội đã biết
source: content/F4-experiments-and-statistics/05-taking-a-sample/02-every-member-a-known-chance.md
source_hash: 64b71374
translator: agent:f4-ch05
reviewed_by: ""
---

Một mẫu công bằng khi bạn lấy phán đoán của chính mình ra khỏi việc chọn. Khoảnh khắc bạn chọn bắt con ếch nào, ngắt lá cỏ nào, hay hỏi người nào, tầm với, con mắt và thói quen của bạn chọn thay cho bạn, và chúng không chọn đều. Con ếch dạn, lá cỏ cao và người sẵn lòng đến tay trước. Cách để chặn điều này là để ngẫu nhiên chọn, dưới một quy tắc cho mọi thành viên của quần thể một cơ hội đã biết để được chọn. Ngẫu nhiên không có mắt và không có thói quen, nên nó không thiên vị góc nào.

Quy tắc giản dị nhất như vậy là mẫu ngẫu nhiên đơn. Hãy liệt kê mọi thành viên của quần thể, cho mỗi thành viên một con số, và rút các số bạn cần một cách ngẫu nhiên, như bạn đã học rút ở Chương 3. Khi đó mọi thành viên có cùng cơ hội để được rút, và con nào ra là do lượt rút ngẫu nhiên định và không do gì về bạn. @fig:f4-05-frame-and-draw cho thấy ý tưởng: một danh sách của cả quần thể bên trái, một tập các lượt rút ngẫu nhiên ở giữa, và một nhúm chúng chọn ra bên phải.

::: figure fig:f4-05-frame-and-draw {fig=f4-05-frame-and-draw width=0.85 alt="Một sơ đồ gồm ba cột, mỗi cột trong một khung. Cột bên trái là một danh sách đánh số mang tiêu đề khung lấy mẫu, với các số từ một đến mười hai xếp thành hai cột, mỗi số cạnh một hình nhỏ đại diện cho một thành viên của quần thể. Cột ở giữa mang tiêu đề rút ngẫu nhiên và cho thấy một con xúc xắc và ba mẩu giấy mang các số bốn, bảy và mười một. Cột bên phải mang tiêu đề mẫu và cho thấy ba thành viên có số được rút, thành viên bốn, bảy và mười một, cũng được tô màu trong danh sách. Một mũi tên chạy từ khung lấy mẫu đến lượt rút và một mũi tên nữa từ lượt rút đến mẫu. Một ghi chú bên dưới ghi mọi thành viên có cùng cơ hội đã biết để được rút."}
Mẫu ngẫu nhiên đơn. Bạn liệt kê cả quần thể, cái khung, cho mỗi thành viên một con số, và rút các số bạn cần một cách ngẫu nhiên. Thành viên bốn, bảy và mười một ra lần này; một lượt rút thứ hai sẽ chọn một bộ ba khác. Vì lượt rút mù trước mọi thứ về các thành viên, mỗi thành viên có cùng cơ hội đã biết để ở trong mẫu.
:::

Danh sách bạn rút từ đó có một cái tên: nó là khung lấy mẫu, cuộn danh của mọi thành viên của quần thể mà từ đó bạn rút. Một cái khung tốt giữ mọi thành viên một lần và không có gì không phải thành viên. Khi cái khung bỏ sót các thành viên, lượt rút không thể với tới họ dù nó công bằng đến đâu, và mẫu chỉ nói thay cho phần của quần thể mà cái khung phủ. Một cuốn danh bạ điện thoại là một cái khung cho những người có điện thoại ghi danh, không cho cả thị trấn, nên một mẫu rút từ nó bỏ sót mọi người không có điện thoại ghi danh trước khi ngẫu nhiên kịp bắt đầu.

::: definition def:f4-05-random-sample (Một mẫu ngẫu nhiên đơn)
Một **mẫu ngẫu nhiên** là một mẫu được rút sao cho mọi thành viên của quần thể có cùng cơ hội đã biết để được chọn, và việc chọn do một mình ngẫu nhiên làm, không do phán đoán của người lấy mẫu. Mỗi thành viên được rút từ một khung lấy mẫu, danh sách mọi thành viên, bằng một quy tắc ngẫu nhiên. Vì ngẫu nhiên mù trước mọi đặc điểm của các thành viên, mẫu không nghiêng về phần nào của quần thể.
:::

"Cơ hội đã biết" rộng hơn "cơ hội bằng nhau", và dạng rộng hơn thường là cái bạn cần ngoài đồng. Bạn không luôn cho mọi thành viên cùng cơ hội. Bạn có thể chia một khu rừng thành những đám dày và những đám thưa và rút nhiều cây hơn từ những đám phủ nhiều đất hơn, điều này cho một cây trong một đám lớn một cơ hội lớn hơn để được rút so với một cây trong một đám nhỏ. Đây vẫn là một mẫu công bằng, vì các cơ hội đã biết và được định bởi một quy tắc, không bởi con mắt bạn, và bạn có thể hiệu chỉnh cho chúng khi tính ước lượng. Cái mà sự công bằng cấm là một cơ hội chưa biết, một cơ hội được định bởi một thành viên ngẫu nhiên gần, dạn hay sẵn lòng đến đâu. Các phương pháp dùng cơ hội đã biết nhưng không bằng nhau, lấy mẫu phân tầng và lấy mẫu cụm, là việc của học về sau; ý tưởng bạn phải giữ bây giờ là sự công bằng sống trong quy tắc đã biết, không trong việc bạn chọn [@cetinkayarundel2024].

::: example ex:f4-05-lawn-blades (Chiều cao của cỏ)
Bạn muốn chiều cao trung bình của cỏ trên một bãi cỏ. Cách sai là đi quanh và ngắt những lá cỏ bắt mắt bạn, vì lá cao bắt mắt và ước lượng của bạn chạy cao. Cách công bằng cho mỗi mảng một cơ hội đã biết. Hãy đặt một cuộn thước dọc mỗi mép bãi cỏ để làm một lưới các ô vuông đánh số, rút một vài ô bằng các số ngẫu nhiên, và trong mỗi ô được rút đo lá cỏ gần một góc cố định nhất. Giờ không lá cỏ nào được chọn vì cao, lượt rút mù trước chiều cao, và trung bình của các lá được đo là một chỉ dẫn công bằng cho chiều cao trung bình của cả bãi cỏ.
:::

::: check chk:f4-05-known-chance
Một người giữ rừng muốn một mẫu công bằng của những cây trong một khu rừng. Cô quyết định đo mọi cây trong vòng mười bước từ lối đi chính, vì chúng dễ với tới. Mọi cây trong rừng có một cơ hội đã biết, bằng nhau để ở trong mẫu của cô không? Hãy nói vì sao, và gọi tên những thành viên mà cái khung bỏ sót.
:::

::: check chk:f4-05-frame-gap
Một hội đồng thị trấn khảo sát ý kiến bằng cách gọi các số rút ngẫu nhiên từ danh sách các điện thoại cố định. Hãy mô tả quần thể mà cái khung thật sự phủ, và gọi tên một nhóm người trong thị trấn mà cái khung bỏ sót trước khi bất kì cuộc gọi nào được thực hiện.
:::
