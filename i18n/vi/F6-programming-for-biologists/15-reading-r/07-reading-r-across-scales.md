---
title: Đọc R qua các thang bậc
source: content/F6-programming-for-biologists/15-reading-r/07-reading-r-across-scales.md
source_hash: "e5416f81"
translator: agent:f6-ch15
reviewed_by: ""
---

Một công thức có dấu ngã thì không có kích cỡ. Cùng một dấu nhỏ ấy nối một màu với một liều phẩm màu, và nối một khu rừng với danh sách loài của nó. Hãy đọc to từng dòng của bảng, nói "được mô hình hoá theo" ở chỗ dấu ngã.

| Bậc | Công thức | Độ dốc nói gì |
| --- | --- | --- |
| Phân tử trong một chiếc cốc | `absorbance ~ spoons` | thêm một thìa phẩm màu thì ánh sáng bị lấy đi thêm bao nhiêu |
| Tế bào trong một bình nuôi | `log(cells) ~ hours` | tế bào sinh sôi nhanh chừng nào, thành một tốc độ cho 1 h |
| Một sinh vật giữa đồng loại | `mass ~ flipper` | con chim có cánh chèo dài hơn 1 mm thì nặng hơn bao nhiêu |
| Một cái cây qua nhiều năm | `circumference ~ age` | thân cây to thêm bao nhiêu trong một ngày |
| Đất và cây cỏ trên đó | `log(species) ~ log(area)` | số mũ mà theo đó số loài tăng cùng diện tích |

Bạn đã biết phần lớn trong số này. Các cốc phẩm màu ở Chương 10, những tế bào nhân đôi ở Chương 4, Hàm, và vùng đất dương rung ở Chương 5. Cái cây đang đợi trong phần bài tập. Trong R, mỗi thứ chỉ cần cùng một dòng ấy, với những cái tên khác ở trong.

Đó là sức mạnh của lối viết này, và nó che đi ba câu hỏi. Hãy hỏi chúng ở mọi bậc.

**Một hàng là gì?** Một chiếc cốc, một bình nuôi, một con chim, một cái cây vào một ngày, một mảnh đất. Hàm `lm` coi mọi hàng là những nhân chứng riêng rẽ. Nếu năm cái cây được đo mỗi cây bảy lần, thì có 35 hàng và năm cái cây, và [[experimental-unit|đơn vị thí nghiệm]] là cái cây. Công thức `circumference ~ age` không nói ra điều này, và tập lệnh sẽ không cảnh báo bạn.

**Logarit làm gì?** Trong `log(cells) ~ hours`, vế trái là một logarit, nên độ dốc là một tốc độ chứ không phải một số đếm tế bào. Trong R, `log` là logarit tự nhiên.

**Cái gì bị bỏ ra ngoài?** Một công thức nêu tên những gì tác giả đã nghĩ tới. Nhiệt độ của bình nuôi, năm bắt chim và đất của khu rừng không đứng trong công thức nào của bảng.
