---
title: Vẽ trước khi thử
source: content/F4-experiments-and-statistics/06-look-first/01-plot-before-you-test.md
source_hash: d7fbb194
translator: agent:f4-ch06
reviewed_by: ""
---

Một phép thử là một cỗ máy biến dữ liệu thành một quyết định. Nó nhận các phép đo của bạn vào ở một đầu và cho một cái có hoặc một cái không ở đầu kia: các nhóm khác nhau, hoặc không. Như mọi cỗ máy, nó làm việc trên thứ bạn đưa vào, và nó không cảnh báo được bạn khi dữ liệu không phải loại nó được dựng ra để xử lí. Cảnh báo đó phải đến từ bạn, và nó đến từ một việc: bạn nhìn dữ liệu trước. Bạn vẽ chúng ra, và bạn đọc bản vẽ, trước khi chạy bất cứ phép thử nào.

Một biểu đồ của dữ liệu cho bạn thấy ba thứ mà không con số đơn lẻ nào giữ được. Nó cho thấy phần giữa, nơi khối lớn các giá trị nằm. Nó cho thấy độ trải, các giá trị vươn xa bao nhiêu về mỗi bên của phần giữa. Và nó cho thấy mọi giá trị lẻ, một điểm nằm xa phần còn lại. Một trung bình cho bạn phần giữa và không gì khác. Một trung bình với một thanh sai số cho bạn phần giữa và một gợi ý về độ trải, mà vẫn không gì về một giá trị lẻ hay hình dạng. Chỉ biểu đồ cho bạn tất cả cùng một lúc.

Hình dạng là phần người ta quên, vì không con số tóm tắt nào gọi tên nó. Hình dạng là việc các giá trị làm một bướu hay hai, đều hay lệch, chụm ở một đầu với một đuôi dài ở đầu kia. @fig:f4-06-opening-plate là trường hợp giản dị nhất: tám con số có trung bình là mười, vẽ trước là một cột rồi là từng điểm. Cột là một khối gọn gàng. Các điểm là hai cụm với một lỗ ở giữa, và trung bình mười rơi vào cái lỗ, trên một giá trị mà không cây con nào có. Cột vừa đúng vừa vô dụng. Nó báo một phần giữa không mô tả dữ liệu nào.

::: check chk:f4-06-why-look
Một người bạn đã đo khối lượng của hai mươi con cá và sắp chạy một phép thử để so chúng với một bể khác. Hãy nêu hai thứ mà một biểu đồ của hai mươi khối lượng có thể cho người bạn thấy mà khối lượng trung bình một mình sẽ giấu đi.
:::

Nhìn trước thì rẻ, và cái giá của việc bỏ qua thì đắt. Một phép thử giả định dữ liệu làm một nhóm sẽ cho một câu trả lời sạch mà sai khi dữ liệu làm hai nhóm. Một phép thử dựng trên trung bình sẽ đuổi theo một giá trị lẻ mà một biểu đồ hẳn đã nêu ra trong một giây. Một khi phép thử đã lên tiếng, câu trả lời của nó trông chắc chắn, và rắc rối bên dưới nó khó thấy. Biểu đồ bắt được rắc rối khi còn dễ bắt, trước khi một con số đã giấu nó đi.

::: example ex:f4-06-two-means-agree (Hai trung bình khớp nhau và hai nhóm thì không)
Một phòng thí nghiệm xử lí một đĩa tế bào bằng một loại thuốc và để một đĩa khác làm đối chứng, rồi đo tế bào phân chia nhanh đến đâu. Cả hai đĩa đều ra một thời gian phân chia trung bình là hai mươi giờ, nên một cái liếc nhanh nói thuốc chẳng làm gì. Một biểu đồ của từng tế bào kể một chuyện khác. Trong đĩa đối chứng các thời gian chụm chặt quanh hai mươi. Trong đĩa được xử lí một nửa tế bào phân chia trong mười hai giờ và một nửa trong hai mươi tám giờ, và hai nửa trung bình lại thành hai mươi. Thuốc đã tách tế bào thành một nhóm nhanh và một nhóm chậm, đó là một hiệu ứng lớn, và các trung bình bằng nhau đã giấu nó. Không ai hẳn đã biết từ hai con số.
:::

Thói quen này đứng trước mọi phương pháp ở phần còn lại của tập sách. Bạn vẽ dữ liệu, bạn nhìn, và chỉ khi đó bạn mới với tới một phép thử. Ba mục kế cho bạn các công cụ để vẽ và đọc một biểu đồ cho tốt: từng điểm cho một mẫu nhỏ, phần giữa và độ trải bằng con số, và biểu đồ hộp cho một mẫu quá lớn để vẽ từng điểm.
