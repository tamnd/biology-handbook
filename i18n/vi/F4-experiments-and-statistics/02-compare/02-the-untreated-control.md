---
title: Đối chứng không xử lí
source: content/F4-experiments-and-statistics/02-compare/02-the-untreated-control.md
source_hash: 82fdc228
translator: agent:f4-ch02
reviewed_by: ""
---

Đối chứng đơn giản nhất là một nhóm không nhận cách xử lí nào, trồng cạnh nhóm được xử lí cùng lúc và cùng chỗ. Gọi nó là đối chứng không xử lí. Việc duy nhất của nó là làm một bản sao thật của nhóm được xử lí ở mọi thứ trừ cách xử lí, để hai nhóm có thể đặt đầu chạm đầu không có gì khác xen vào. Chữ cạnh mang phần lớn sức nặng. Một đối chứng chỉ đáng có khi nó chạy cùng thời gian và dưới cùng điều kiện với cách xử lí, vì một nguyên nhân bạn không đối chứng có thể đi kèm theo thời gian hay nơi chốn và làm hỏng phép so sánh.

Để thấy vì sao cạnh lại quan trọng, hãy nhìn đối chứng mà người ta với tới đầu tiên, và vì sao nó thất bại. Dễ bị cám dỗ để dùng chính nhóm được xử lí làm đối chứng của nó: đo nó trước cách xử lí, trao cách xử lí, đo nó sau, và gọi thay đổi là hiệu ứng. Đây là phép thử trước-và-sau, và nó vứt bỏ đúng cái thứ mà đối chứng dùng để làm. Giữa cái trước và cái sau, thời gian trôi qua, và qua thời gian đó sinh vật sống thay đổi vì những lí do riêng của nó. Một bệnh nhân bị cảm đo trước một thuốc và sau một tuần không được đặt cạnh điều gì sẽ xảy ra dù sao; cơn cảm sẽ phai trong một tuần bất kể. Phép thử trước-và-sau lẫn lộn hiệu ứng của cách xử lí với hiệu ứng của thời gian.

@fig:f4-02-before-after đặt phép thử yếu cạnh phép thử công bằng. Trong phép thử trước-và-sau, một nhóm được theo dõi qua thời gian, và toàn bộ thay đổi được quy cho cách xử lí, dù thời gian được tự do gây ra nó. Trong phép thử song song, một nhóm đối chứng chạy cạnh nhóm được xử lí qua cùng thời gian, nên thay đổi mà thời gian mang lại hiện ra ở cả hai, và chỉ thay đổi thêm ở nhóm được xử lí mới thuộc về cách xử lí.

::: figure fig:f4-02-before-after {fig=f4-02-before-after width=0.95 alt="Hai bảng tương phản một thiết kế yếu và một thiết kế công bằng. Bảng trái tiêu đề trước và sau, một nhóm. Một trục thời gian chạy từ trái sang phải từ một phép đo trước tới một phép đo sau, với cách xử lí được trao ở giữa, và toàn bộ thay đổi dọc trục thời gian được đóng ngoặc và ghi nhãn được coi là cách xử lí. Một ghi chú cảnh báo ghi thời gian cũng đổi. Bảng phải tiêu đề đối chứng song song. Hai trục thời gian chạy cạnh nhau dọc cùng một quãng thời gian từ cùng một điểm xuất phát. Trục trên là nhóm được xử lí và trục dưới là nhóm đối chứng. Cả hai tăng theo thời gian, nhưng cái được xử lí tăng nhiều hơn. Một dấu ngoặc giữa hai điểm kết thúc ghi nhãn hiệu ứng, với một ghi chú ghi thời gian đổi cả hai, nên chỉ thay đổi thêm là cách xử lí."}
Cái bẫy trước-và-sau đối lại một đối chứng song song. Theo dõi một nhóm qua thời gian làm lẫn cách xử lí với thời gian. Một nhóm đối chứng chạy cạnh nhóm được xử lí cho thấy một mình thời gian sẽ đổi mọi thứ bao nhiêu, nên chỉ thay đổi thêm thuộc về cách xử lí.
:::

Hai nguyên nhân đi kèm với thời gian và nơi chốn hiện lên lần này qua lần khác, nên đáng nêu tên. Cái đầu là sự trôi của chính sinh vật sống: lớn, lành, hồi phục và sức kéo của mùa. Cái thứ hai là mọi thứ trong bối cảnh thay đổi từ lần chạy này sang lần chạy khác: thời tiết, mẻ thuốc thử, tay của một người làm khác, giờ trong ngày. Một đối chứng chạy ở một thời gian khác hay một nơi khác để những thứ này đi kèm với cách xử lí, rối với nó theo lối Chương 1 đã cảnh báo. Một nguyên nhân đi kèm với cách xử lí theo lối này là một yếu tố gây nhiễu [[confounder>|yếu tố gây nhiễu]], và cách phòng đầu tiên chống nó là chạy đối chứng cạnh cách xử lí, không phải trước nó hay ở nơi khác.

::: example ex:f4-02-wound-cream (Một kem vết thương có và không có đối chứng)
Một nhà sản xuất tuyên bố một kem làm lành vết cắt nhanh hơn. Phép thử yếu xử lí mười vết cắt bằng kem và báo rằng cả mười đã lành trong một tuần. Vết cắt lành trong một tuần mà không cần kem nào, nên bản báo chẳng cho thấy gì. Phép thử công bằng lấy các vết cắt giống nhau, băng một nửa bằng kem và để một nửa không xử lí, trên cùng những người qua cùng một tuần, và so sự lành của hai nửa. Nếu các vết cắt được xử lí lành nhanh hơn các vết cắt không xử lí chạy cạnh chúng, khoảng cách thuộc về kem. Đối chứng không xử lí cung cấp sự lành sẽ đã xảy ra dù sao.
:::

::: check chk:f4-02-before-after
Một phòng tập đo trọng lượng mà hai mươi hội viên nâng được, cho tất cả theo một kế hoạch tập mới trong ba tháng, và đo lại. Các trọng lượng cao hơn. Hãy nêu một lí do, khác với kế hoạch, vì sao các trọng lượng có thể đã tăng, và nói đối chứng nào phòng tập lẽ ra phải chạy.
:::

Đối chứng không xử lí trả lời câu hỏi thời gian và nơi chốn sẽ làm gì một mình. Nó chưa trả lời câu hỏi thứ hai: liệu hành vi xử lí, tách khỏi chính cách xử lí, có đổi kết quả không. Đó là việc của mục tiếp theo.
