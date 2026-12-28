---
title: Bao nhiêu lần xáo
source: content/F4-experiments-and-statistics/09-the-shuffle/05-how-many-shuffles.md
source_hash: 1550c45b
translator: agent:f4-ch09
reviewed_by: ""
---

Sáu cây con cho hai mươi lần chia, ít đủ để liệt kê. Thí nghiệm thật thì lớn hơn, và số lần chia tăng nhanh. Mười đơn vị chia năm chọi năm cho hai trăm năm mươi hai lần chia, vẫn liệt kê được. Hai mươi đơn vị chia mười chọi mười cho hơn một trăm tám mươi nghìn. Bốn mươi đơn vị cho nhiều lần chia hơn số giây trong tuổi của vũ trụ. Bạn không thể liệt kê chúng, và bạn không cần. Thay vào đó bạn lấy một mẫu ngẫu nhiên lớn trong số đó, và phần của mẫu đó cực đoan bằng kết quả của bạn ước lượng giá trị p mà bạn lẽ ra có từ danh sách đầy đủ.

Công thức đổi ở một chỗ. Chỗ ví dụ nhỏ tính thống kê cho mọi lần chia, giờ bạn rút một lần chia ngẫu nhiên, nhiều lần liên tiếp: xáo các nhãn, cho điểm thống kê, và giữ số đếm thống kê xáo vươn xa bằng cái thật bao nhiêu lần. Làm thế mười nghìn lần, và phần của mười nghìn vươn xa bằng kết quả của bạn là ước lượng giá trị p của bạn. Mỗi lần xáo là một lần chia ngẫu nhiên mới, nên ước lượng được dựng theo cùng cách với phép đếm đầy đủ, từ một mẫu các lần chia thay vì tất cả chúng. Đây là phép thử hoán vị như một máy tính chạy nó, và đó là dạng bạn sẽ dùng cho bất kì mẫu nào quá lớn để liệt kê.

Vì ước lượng đến từ một mẫu các lần chia, nó mang một chút rung: chạy lại mười nghìn lần xáo với một khởi đầu khác thì phần ấy nhích đi một chút. Cái rung được đặt bởi số lần xáo bạn rút, và không gì khác. @fig:f4-09-more-shuffles cho thấy ước lượng lắng xuống khi số lần xáo leo lên: với một trăm lần xáo ước lượng nảy quanh giá trị thật, với mười nghìn nó nằm sát, và với một trăm nghìn nó hầu như không nhúc nhích. Giá trị thật ở đây là cái mà danh sách đầy đủ sẽ cho; các lần xáo chỉ ước lượng nó, và nhiều lần xáo hơn ước lượng nó sắc hơn.

::: figure fig:f4-09-more-shuffles {fig=f4-09-more-shuffles width=0.85 alt="Một đồ thị của giá trị p ước lượng theo trục đứng so với số lần xáo theo trục ngang, trục ngang đánh dấu một trăm, một nghìn, mười nghìn và một trăm nghìn trên một thang kéo giãn. Một đường nét đứt phẳng chạy ngang tại giá trị p thật, 0,05. Tám điểm tại một trăm lần xáo rải rộng trên và dưới đường; tại một nghìn các điểm nằm gần hơn; tại mười nghìn còn gần hơn; tại một trăm nghìn chúng nằm gần như trên đường. Một dải được tô quanh đường hẹp lại từ trái sang phải, cho thấy độ phân tán của ước lượng co lại khi số lần xáo tăng."}
Ước lượng của giá trị p theo số lần xáo. Mỗi điểm là một lần chạy mô phỏng của phép kiểm định trong chương này, tám lần chạy ở mỗi số lần xáo, và giá trị một phía thật là 0,05. Với ít lần xáo ước lượng rải rộng quanh giá trị thật; khi số lần xáo tăng độ phân tán co lại và ước lượng lắng xuống đường. Dải vươn ra hai sai số chuẩn về mỗi phía của giá trị thật, và nó hẹp lại theo căn bậc hai của số lần xáo.
:::

Quy tắc đằng sau dải hẹp lại là quy tắc bạn đã gặp cho độ phân tán của một trung bình ở Chương 8. Cái rung của ước lượng co lại theo căn bậc hai của số lần xáo, nên để giảm cái rung một nửa bạn rút gấp bốn lần số lần xáo, và để co nó mười lần bạn rút gấp một trăm lần. Điều này rẻ với một máy tính, nên người ta rút mười nghìn hay một trăm nghìn lần xáo và cái rung rơi xuống dưới bất cứ thứ gì có thể đổi một quyết định. Số lần xáo là của bạn để đặt, và nó mua độ sắc ở một mức giá đã biết.

::: check chk:f4-09-how-many
Bạn chạy một phép thử hoán vị với một nghìn lần xáo và ước lượng của giá trị p rung khoảng ba trong một nghìn từ lần chạy này sang lần chạy khác. Bạn muốn cắt cái rung đó xuống khoảng ba trong mười nghìn. Áng chừng bạn nên rút bao nhiêu lần xáo, và vì sao?
:::

Hãy giữ hai trường hợp tách nhau trong đầu. Khi mẫu đủ nhỏ để liệt kê mọi lần chia, như với sáu cây con, bạn có giá trị p chính xác không rung chút nào, vì bạn đã đếm trọn phân bố không. Khi mẫu quá lớn để liệt kê, bạn lấy mẫu các lần chia và có một ước lượng mà độ sắc của nó bạn đặt bằng số lần xáo. Dù theo cách nào thì cái lí lẽ vẫn là cái từ đầu chương: giữ các nhãn là tùy ý, cho điểm mọi lần chia bạn có thể, và đọc kết quả của bạn so với chúng. Số lần xáo là chuyện bạn vẽ bức tranh mịn tới đâu, không phải chuyện bức tranh có nghĩa gì.
