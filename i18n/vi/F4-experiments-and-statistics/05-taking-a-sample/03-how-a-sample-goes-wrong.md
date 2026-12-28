---
title: Một mẫu đi sai thế nào
source: content/F4-experiments-and-statistics/05-taking-a-sample/03-how-a-sample-goes-wrong.md
source_hash: 6e0dd2bf
translator: agent:f4-ch05
reviewed_by: ""
---

Một mẫu đi sai khi cách bạn thu nó nghiêng về một số thành viên của quần thể và rời xa số khác. Cái nghiêng ấy lặng lẽ, vì phép đếm bạn làm là thành thật và số học là đúng; cái lỗi nằm trước phép đếm, ở chỗ ai lọt vào mẫu ngay từ đầu. Cái nghiêng đều này, gắn vào phương pháp thu, là thiên lệch lấy mẫu, và nó là cái lỗi duy nhất của chương này mà không sự cẩn thận nào trong phép đếm và không cỡ mẫu nào sửa được.

::: definition def:f4-05-sampling-bias (Thiên lệch lấy mẫu)
**Thiên lệch lấy mẫu** là một cái nghiêng đều trong một ước lượng, đến từ cách mẫu được thu, khi phương pháp cho một số thành viên của quần thể một cơ hội lớn hơn để ở trong mẫu so với số khác vì những lí do gắn với cái đang được đo. Khi đó mẫu là một bản sao nhỏ của một phần của quần thể, không phải của toàn thể, và ước lượng nghiêng cùng một hướng mỗi lần, dù mẫu lớn lên bao nhiêu.
:::

Thiên lệch mang nhiều khuôn mặt, và biết các khuôn mặt thường gặp theo tên là có ích.

Khuôn mặt thứ nhất là thiên lệch chọn, nơi cách bạn với vào quần thể thiên về những thành viên dễ với tới. Phép đếm chim ở máng ăn là thiên lệch chọn: chim dạn đến máng ăn và chim nhát giữ trong hàng rào, nên một phép đếm ở máng ăn giữ quá nhiều chim dạn và bỏ sót những con nhát. Những lá cỏ bắt mắt bạn là thiên lệch chọn: lá cao dễ thấy và dễ ngắt hơn, nên mẫu ngắt được chạy cao. Những cây bên lối đi là thiên lệch chọn: mép một cánh đồng dễ đi, nên một lượt đi dọc mép đo những cây mép, vốn được nhiều ánh sáng hơn và ít chen chúc hơn những cây sâu trong vụ mùa. Trong mỗi trường hợp phương pháp với tới một loại thành viên, và ước lượng nghiêng về loại ấy. @fig:f4-05-near-the-path đặt lượt đi dọc lối mòn cạnh một mẫu công bằng của cùng cánh đồng.

::: figure fig:f4-05-near-the-path {fig=f4-05-near-the-path width=1 alt="Hai bản đồ của cùng một cánh đồng hình chữ nhật, mỗi bản đồ chấm những kí hiệu cây nhỏ, cao gần mép dưới, nơi một lối đi chạy qua, và thấp ở giữa và phía xa. Bản đồ bên trái mang tiêu đề mẫu dễ. Một mũi tên lượn sóng bám lối đi dọc mép dưới, và chỉ năm cây nó đi qua, tất cả là cây mép cao, được khoanh tròn. Một ghi chú ghi lấy mẫu dọc lối đi, ước lượng cao lên. Bản đồ bên phải mang tiêu đề mẫu công bằng. Cánh đồng được phủ một lưới các ô vuông bằng nhau, sáu ô được tô bóng bằng các số ngẫu nhiên và trải khắp cả cánh đồng, gần và xa, và những cây bên trong các ô được tô, cao và thấp như nhau, được khoanh tròn. Một ghi chú ghi các ô rút ngẫu nhiên, ước lượng công bằng."}
Hai cách lấy mẫu những cây của một cánh đồng. Bên trái người lấy mẫu đi dọc lối đi dễ bên mép và đo những cây ở đó, vốn cao vì mép nhiều ánh sáng và ít chen chúc, nên ước lượng chiều cao trung bình chạy cao. Bên phải cánh đồng được chia thành các ô vuông bằng nhau, sáu ô được rút ngẫu nhiên và với khắp cả cánh đồng, và những cây trong chúng, cây mép cao và cây chen chúc thấp như nhau, cho một ước lượng công bằng.
:::

Khuôn mặt thứ hai là thiên lệch không trả lời, nơi bạn với tới cả quần thể nhưng chỉ một phần của nó trả lời, và phần trả lời khác với phần không trả lời. Một bảng câu hỏi để lại trong một phòng khám được điền bởi những bệnh nhân cảm thấy mạnh mẽ, nên một phép đếm lời than phiền từ các tờ được trả lại chạy cao. Một chương trình gọi vào trên phát thanh nghe từ những thính giả quan tâm đủ để gọi, họ hiếm khi là một bản sao công bằng của thị trấn. Những người không trả lời không vắng mặt một cách ngẫu nhiên; họ vắng mặt vì một lí do, và lí do ấy thường gắn với đúng cái bạn đang hỏi.

Khuôn mặt thứ ba là mẫu tiện lợi, nơi bạn lấy những thành viên đến tay dễ, những con ếch ở đầu gần của cái ao, những học sinh trong lớp của chính bạn, những người tình nguyện bước ra, và để chúng đại diện cho toàn thể. Một mẫu tiện lợi là mặc định của một nghiên cứu vội, và nó lệch mỗi khi sự dễ với tới gắn với cái bạn đo, điều thường xảy ra. Người tình nguyện cho một nghiên cứu về tập thể dục hăng với tập thể dục hơn người trung bình. Đầu gần của cái ao giữ những con ếch đã không bơi đi. Sự dễ không bao giờ trung lập.

Cái buộc ba khuôn mặt lại với nhau là điều này: trong mỗi khuôn mặt, cơ hội của một thành viên để ở trong mẫu phụ thuộc vào điều gì đó về thành viên ấy mà cũng liên quan đến cái bạn đang đo. Chim dạn, lá cao, cảm xúc mạnh và người tình nguyện hăng đều vừa dễ lấy mẫu hơn vừa khác ở đặc điểm được đo, nên mẫu nghiêng và ước lượng nghiêng theo. Khi cơ hội được lấy mẫu của một thành viên chẳng dính gì đến đặc điểm được đo, thì không có thiên lệch, chỉ có cái lắc lư thành thật của lượt rút.

::: check chk:f4-05-name-the-bias
Với mỗi nghiên cứu, hãy gọi tên khuôn mặt của thiên lệch đang hoạt động, chọn, không trả lời hay tiện lợi, và nói ước lượng nghiêng về phía nào. (a) Một cuộc khảo sát về giờ làm việc được gửi cho một nghìn người, và một phần năm trả lời chủ yếu là những người có nhiều thời gian rỗi. (b) Để ước lượng khối lượng trung bình của cá trong một cái hồ, một người câu báo cáo khối lượng những con cá anh ta câu được bằng một cái lưỡi câu lớn. (c) Một học sinh đo nhiệt độ không khí của khu rừng dùng các số đọc từ khoảng trống nắng nơi lối đi bắt đầu.
:::

::: check chk:f4-05-when-no-bias
Bạn cân những con bọ cánh cứng bắt trong các bẫy hố đặt trong các ô vuông rút ngẫu nhiên khắp một vùng đất hoang. Một đồng nghiệp lo rằng các bẫy chỉ bắt những con bọ đi bộ. Nếu mọi loại bọ bạn muốn nói về đều đi trên mặt đất, thì mẫu có lệch cho mục đích của bạn không? Hãy giải thích theo chuyện cơ hội bị bắt có gắn với khối lượng bạn đo hay không.
:::
