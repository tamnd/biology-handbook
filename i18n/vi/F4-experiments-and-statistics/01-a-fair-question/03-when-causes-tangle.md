---
title: Khi các nguyên nhân rối vào nhau
source: content/F4-experiments-and-statistics/01-a-fair-question/03-when-causes-tangle.md
source_hash: 1cd23310
translator: agent:f4-ch01
reviewed_by: ""
---

Cách thường gặp nhất mà một phép thử đi sai là hai thứ đổi cùng nhau. Bạn định đổi một thứ, nhưng một thứ thứ hai đi theo cùng nó, ẩn trong bản kế hoạch, và giờ hai thứ di chuyển như một cặp. Khi kết quả đến, bạn không thể nói thứ nào trong cặp gây ra nó. Hai nguyên nhân bị rối vào nhau.

Hãy nhìn lại các con nòng nọc ấm, nhưng làm vụng. Bạn đặt một bể trên một bệ cửa sổ ấm và giữ bể kia trong một tủ mát. Bạn nghĩ mình đang thử sự ấm. Nhưng bệ cửa sổ cũng sáng, còn tủ thì tối. Sự ấm và ánh sáng giờ đổi cùng nhau: bể ấm là bể sáng, và bể mát là bể tối. Nếu nòng nọc trên bệ cửa sổ lớn nhanh hơn, đó là do sự ấm hay ánh sáng? Phép thử không nói được. Hai nguyên nhân đi theo nhau, nên kết quả chia cho cả hai và chẳng ghim vào đâu.

@fig:f4-01-tangled-cause vẽ sự rối. Bạn muốn một mũi tên sạch từ sự ấm đến sự lớn. Thay vào đó một thứ thứ ba, vị trí, lái cả sự ấm lẫn ánh sáng, và ánh sáng có mũi tên riêng của nó đến sự lớn. Sự lớn bạn đo được có thể chảy xuống theo lối nào cũng được. Một nguyên nhân đi theo cùng nguyên nhân bạn định nghiên cứu, và có thể tự nó giải thích kết quả, là một yếu tố gây nhiễu, và các tập về sau nghiên cứu nó kĩ [[confounder>|yếu tố gây nhiễu]].

::: figure fig:f4-01-tangled-cause {fig=f4-01-tangled-cause width=0.8 alt="Một sơ đồ của các nguyên nhân rối. Bên trái một ô ghi sự ấm, bên phải một ô ghi ánh sáng, và ở dưới cùng một ô ghi sự lớn. Một mũi tên đứt nét từ sự ấm đến sự lớn được đánh dấu là liên hệ bạn muốn đo. Ở trên cùng một ô thứ tư ghi vị trí, bệ cửa sổ hay cái tủ. Hai mũi tên liền chạy xuống từ vị trí, một đến sự ấm và một đến ánh sáng, và một mũi tên liền chạy từ ánh sáng đến sự lớn. Vì vị trí đặt cả sự ấm lẫn ánh sáng, sự ấm và ánh sáng đổi cùng nhau, và sự lớn có thể chảy theo một trong hai lối. Một ghi chú ở giữa ghi sự ấm và ánh sáng bị rối vào nhau, nên phép thử không thể phân biệt chúng."}
Vì sao phép thử trên bệ cửa sổ thất bại. Bạn muốn mũi tên đứt nét từ sự ấm đến sự lớn. Nhưng vị trí đặt cả sự ấm lẫn ánh sáng cùng một lúc, nên hai thứ đổi cùng nhau, và sự lớn bạn đo được có thể đến từ bên nào cũng được. Các nguyên nhân bị rối vào nhau.
:::

Cách chữa là quy tắc của mục trước: đổi một thứ. Giữ cả hai bể trong cùng ánh sáng, và chỉ đổi sự ấm, với một bộ sưởi ở bể này và không ở bể kia. Giờ ánh sáng được giữ như nhau, nên nó không còn giải thích được một khác biệt, và sự ấm đứng một mình là thứ duy nhất khác. Sự rối bị cắt bằng cách giữ nguyên nhân thứ hai đứng yên.

Các mối rối bạn gọi tên được, như ánh sáng, bạn cắt bằng cách giữ chúng như nhau. Trường hợp khó hơn là mối rối bạn không gọi tên được. Hai nhóm cây con, trồng cạnh nhau với cùng cách chăm, vẫn khác nhau ở một trăm cách nhỏ bạn chẳng bao giờ thấy: một chút khoáng này nhiều hơn trong chậu này, một hạt khởi đầu mạnh hơn trong chậu kia. Bạn không thể giữ yên thứ bạn không gọi tên được. Công cụ cho các khác biệt không thấy được là ngẫu nhiên: nếu bạn để một đồng xu quyết định cây con nào vào nhóm nào, các khác biệt không thấy được rơi lên cả hai nhóm như nhau, và không cái nào có thể đi theo cùng xử lí. Đó là việc của @sec:what-an-experiment-cannot-settle chỉ ra và của Chương 3 dựng đầy đủ.

::: example ex:f4-01-ward-tangle (Khu bệnh bận rộn)
Một bệnh viện thấy rằng các bệnh nhân được cho một thuốc giảm đau mới hồi phục nhanh hơn các bệnh nhân được cho thuốc cũ. Nhưng thuốc mới được thử trước ở khu thường, nơi bệnh nhân ít nặng hơn, trong khi thuốc cũ ở lại khu hồi sức tích cực, nơi bệnh nhân nặng hơn. Thuốc và khu đổi cùng nhau: thuốc mới là nhóm ít nặng, thuốc cũ là nhóm nặng hơn. Hồi phục nhanh hơn có thể đến từ thuốc hay từ việc bệnh nhân ít nặng hơn ngay từ đầu. Hai thứ bị rối vào nhau, và phép so sánh không thể tách chúng. Một phép thử công bằng sẽ cho hai thuốc vào các bệnh nhân giống nhau trên cùng một khu.
:::

::: check chk:f4-01-name-tangle
Một nghiên cứu báo rằng các thị trấn bán nhiều kem hơn có nhiều ca cháy nắng hơn, và gợi ý rằng kem gây cháy nắng. Hãy nêu thứ thứ ba lái cả hai, và nói nó rối hai thứ ấy thế nào.
:::

::: check chk:f4-01-cut-tangle
Trong ví dụ khu bệnh bận rộn, hãy nêu một thay đổi duy nhất cho bản kế hoạch có thể cắt sự rối giữa thuốc và mức độ nặng của bệnh nhân.
:::
