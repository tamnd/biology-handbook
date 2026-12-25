---
title: Lỗi thường gặp
source: content/F4-experiments-and-statistics/04-the-unit/03-the-common-fault.md
source_hash: 6c5e2850
translator: agent:f4-ch04
reviewed_by: ""
---

Giờ hãy gọi tên lỗi. Nó xảy ra khi bạn lấy các lần nhìn vào một đơn vị, các lần lặp kĩ thuật, và đếm chúng như thể mỗi lần là một đơn vị của riêng nó. Bạn gộp một trăm tế bào của mỗi con chuột vào một đống ba trăm, và bạn chạy phép thử như thể bạn có ba trăm lần thử độc lập. Phép thử tin bạn. Nó báo cáo một độ tản và một giá trị p dựng trên ba trăm, và cả hai đều nhỏ hơn sự thật nhiều, vì phần lớn ba trăm ấy là cùng vài con vật nhìn đi nhìn lại.

::: definition def:f4-04-pseudoreplication (Giả lặp)
**Giả lặp** là việc coi các lần nhìn lại một đơn vị như thể chúng là những đơn vị độc lập, sao cho phép đếm đơn vị bị thổi phồng và độ tản bị nói ít đi. Nghiên cứu báo cáo nhiều lần lặp hơn nó đã chạy. Cái tên nói nó rõ: các lần lặp thêm không có thật, chúng là một bản sao của những đơn vị bạn đã có.
:::

Lỗi dễ rơi vào vì nghiên cứu bị thổi phồng trông đẹp hơn ở mọi cách bắt mắt. Nó có n lớn hơn. Các thanh sai số của nó ngắn hơn. Giá trị p của nó nhỏ hơn. Một người đọc lướt qua hình thấy một kết quả chặt, chắc. Mỗi dấu hiệu mạnh ấy đều do phép đếm sai sinh ra, không phải do sinh học. Thuốc không có khả năng tác dụng trên con chuột kế hơn điều ba con chuột trung thực đã nói. Sự chắc chắn ấy vay từ các tế bào vốn chưa bao giờ tự do bất đồng.

::: misconception mis:f4-04-more-measurements
Một người đọc nghĩ rằng đo thêm tế bào mỗi con chuột làm nghiên cứu mạnh hơn, vì nhiều con số hơn hẳn phải nghĩa là nhiều chứng cứ hơn. Nhiều con số hơn về cùng những con chuột là nhiều chi tiết hơn về những con chuột đó, không phải nhiều chuột hơn. Quá vài lần nhìn cần để ghim giá trị của mỗi con vật, tế bào thêm gần như không thêm gì vào sự chắc chắn của bạn rằng thuốc có tác dụng trên chuột, vì chúng không nói cho bạn gì về một con chuột bạn chưa thấy. Chứng cứ cho lời tuyên bố lớn lên theo số con vật, không theo số lần nhìn. Xem @sec:why-it-fools-you để biết vì sao các lần nhìn thêm sớm ngừng giúp ích.
:::

Giả lặp mặc nhiều áo, và biết các áo thường gặp thì có ích. Loại lồng nhau là nghiên cứu chuột: nhiều phép đo bên trong mỗi đơn vị, gộp như thể phẳng. Loại lặp lại đo một đơn vị đi đo lại theo thời gian, cùng một cây mỗi tuần, và đếm mỗi tuần như một cây mới. Loại dùng chung đặt tất cả đơn vị được xử lí ở một nơi và tất cả đối chứng ở một nơi khác, một bể, một kệ, một lồng ấp, sao cho mọi thứ cái nơi ấy làm đi cùng với xử lí và đơn vị thật là cái nơi, không phải con vật. Trong mỗi trường hợp phép đếm trung thực là số đơn vị độc lập, và cái bẫy là đếm các lần nhìn.

::: example ex:f4-04-one-incubator (Hai lồng ấp)
Một nghiên cứu nuôi tế bào được xử lí trong một lồng ấp và tế bào đối chứng trong một lồng ấp thứ hai, rồi đếm mỗi đĩa là một đơn vị, mười hai so với mười hai. Nhưng xử lí bị rối với lồng ấp: nếu lồng ấp được xử lí chạy ấm hơn một chút, mọi đĩa được xử lí lớn nhanh hơn vì sự ấm, không vì xử lí. Đơn vị thật là lồng ấp, và nghiên cứu có một ở mỗi bên. Mười hai đĩa trong một lồng ấp là mười hai lần nhìn vào một cài đặt, không phải mười hai lần thử của xử lí. Đây là áo dùng chung của cùng một lỗi.
:::

Lazic và các cộng sự đọc một mẫu các nghiên cứu dùng tế bào và con vật và hỏi, trong mỗi cái, các tác giả đã đếm gì làm n. Ở gần một nửa, phép đếm là các lần nhìn chứ không phải các đơn vị, nên sự chắc chắn được báo cáo lớn hơn điều dữ liệu kiếm được [@lazic2018]. Lỗi không phải một dấu của những người làm việc cẩu thả. Nó dễ phạm, dễ bỏ sót khi duyệt, và được thưởng bởi cái hình chặt hơn nó sinh ra. Cách giữ chống lại nó là gọi tên đơn vị trước, mỗi lần, trước khi bạn đếm.

::: check chk:f4-04-spot-it
Một bài báo cho một loại thuốc vào hai con chuột cống và một giả dược vào hai con cống, ghi nhịp tim của mỗi con một lần mỗi phút trong một giờ, và báo cáo rằng thuốc đã đổi nhịp tim với một giá trị p là 0,001, dựa trên n là 120 mỗi nhóm. Hãy gọi tên lỗi, nói n thật là bao nhiêu, và nói 120 thật ra đếm cái gì.
:::

::: check chk:f4-04-which-coat
Một người trồng thử một loại phân bón bằng cách đặt tất cả cây được cho ăn trên một băng ghế nắng và tất cả cây không được cho ăn trên một băng ghế râm, với ba mươi cây trên mỗi băng, và đếm n là ba mươi. Đây là áo nào của giả lặp, và đơn vị thật là gì?
:::
