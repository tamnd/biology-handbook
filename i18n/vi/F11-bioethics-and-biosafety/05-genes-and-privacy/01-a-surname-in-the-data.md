---
title: Một cái họ trong dữ liệu
source: content/F11-bioethics-and-biosafety/05-genes-and-privacy/01-a-surname-in-the-data.md
source_hash: "cf7deb98"
translator: agent:f11-ch05
reviewed_by: ""
---

Năm 2000, nhà khoa học máy tính Latanya Sweeney đặt câu hỏi: ở Hoa Kỳ, bao nhiêu người có ngày sinh, giới tính và mã bưu chính năm chữ số không trùng với một ai khác?

Từ cuộc tổng điều tra dân số năm 1990, báo cáo ước tính rằng 216 triệu trong 248 triệu người, tức 87 phần trăm, nhiều khả năng là người duy nhất có ba thông tin của mình [@sweeney2000]. Không thông tin nào trong ba điều ấy là bí mật, và không điều nào tự nó là một cái tên. Gộp lại, chúng làm việc như một cái tên.

Sáu năm sau, Philippe Golle làm lại công việc này và được một con số nhỏ hơn: 61 phần trăm, cũng với cuộc điều tra ấy [@golle2006]. Hai báo cáo thống nhất ở điểm chính: con số ấy lớn hơn một nửa.

## Hai từ để bắt đầu

::: definition def:re-identification (Tái định danh) {lean="none: a term in words and not a mathematical statement"}
**Tái định danh** là tìm ra một hồ sơ thuộc về ai, sau khi tên đã được xoá khỏi hồ sơ.
:::

::: definition def:genetic-privacy (Quyền riêng tư di truyền) {lean="none: a term in words and not a mathematical statement"}
**Quyền riêng tư di truyền** là quyền lợi của một người trong việc quyết định ai được biết gene của mình nói gì, về mình và về họ hàng của mình, và điều ấy được dùng vào việc gì.
:::

Nó khác với sự riêng tư của một tài khoản ngân hàng ở ba điểm. Mật khẩu thì đổi được sau khi bị đánh cắp, còn hệ gene thì không. Một phần của hệ gene là phần chung với những người chưa bao giờ được hỏi. Và hai mươi năm nữa nó có thể nói nhiều hơn hôm nay, vì cách đọc ngày càng giỏi lên trong khi văn bản vẫn như cũ.

## Một ngôi làng và một chiếc vòng tay

Bạn có thể thấy vấn đề mà không cần đến một gene nào. Hãy lấy "Đèn bên đầm lầy", bản kế hoạch nghiên cứu hư cấu đi suốt tập sách này. Sáu mươi người lớn của một ngôi làng đeo một chiếc vòng tay ghi lại lúc nào họ cử động và lúc nào họ nằm yên. Nhóm nghiên cứu định đưa dữ liệu lên mạng "không kèm tên", với giới tính và năm sinh của từng người.

::: example ex:f11-05-village-count (Bao nhiêu trong sáu mươi người nổi bật lên?)
Chúng tôi để một chương trình tạo số ngẫu nhiên rút ra sáu mươi người lớn từ 20 đến 79 tuổi. Trong số đó, 45 người là người duy nhất có giới tính và năm sinh của mình. Tỉ lệ là
$$ 45/60 = 0.75. $$
Một người hàng xóm biết tuổi của họ có thể nhận ra ba trong bốn người lớn. Khi gộp mười năm vào một ô thì không ai đứng một mình, và ô nhỏ nhất có hai người.
:::

Như thế đã đủ chưa? Trong một ô có hai người, mỗi người biết ngay người kia là ai. Và chính chiếc vòng tay cũng lên tiếng. Nếu có một người đêm nào cũng dậy lúc hai giờ, cả làng biết ai là người nướng bánh mì. Một hồ sơ an toàn hơn khi các thông tin được làm thô đi, và cũng kém hữu ích hơn.

## Từ "ẩn danh" có đúng không?

Ở Liên minh châu Âu, dữ liệu mà không ai dẫn ngược về được một con người là dữ liệu ẩn danh, và luật về dữ liệu cá nhân không áp dụng cho chúng. Để quyết định một danh sách nằm ở phía nào, "cần tính đến mọi phương tiện có khả năng hợp lí sẽ được dùng" để tìm ra người ấy [@gdpr2016, Recital 26].

Điều này phụ thuộc vào việc còn có những danh sách nào khác. Vì thế một danh sách có thể là ẩn danh lúc được lập và không còn ẩn danh mười năm sau, trong khi không ai động vào nó.

Những từ an toàn hơn nói rõ người ta đã làm gì. *Không kèm tên*: các tên đã bị xoá. *Được mã hoá*: một con số đứng thay cho tên, và có người giữ tờ giấy nối hai thứ lại. Khi ấy câu hỏi tiếp theo là ai giữ tờ giấy đó.

## Đóng cửa lại, hay nói rằng cửa đang mở?

Sau năm 2013 có hai cách trả lời.

*Đặt thêm nhiều thứ sau một cánh cửa.* Laura Rodriguez và ba đồng nghiệp ở Viện Y tế Quốc gia Hoa Kỳ mô tả cách này. Danh sách vẫn hữu ích, và một thông tin chỉ ra con người thì không còn mở cho tất cả mọi người nữa [@rodriguez2013]. Lí do mạnh nhất là một rào chắn nhỏ chặn được nhiều tổn hại, vì có người thấy ai đang hỏi. Vấn đề khó nhất của nó là hệ gene vẫn ở lại trong phần mở. Cánh cửa cũng làm chậm công việc lương thiện.

*Đừng hứa điều không giữ được.* Năm 2008, Jeantine Lunshof và ba đồng tác giả đã viết rằng không ai có thể thành thật hứa giữ kín một hệ gene đầy đủ. Họ đề nghị sự chấp thuận mở: chỉ những ai chấp nhận rằng mình có thể bị tìm ra mới tham gia [@lunshof2008]. Lí do mạnh nhất là cách này không lừa ai. Vấn đề khó nhất của nó là ai sẽ nói có. Người có việc làm ổn định và bảo hiểm tốt chấp nhận nguy cơ dễ hơn, còn những người anh em họ của người tình nguyện thì không có mặt trong phòng.

Một sự kiện có thể làm nghiêng cán cân là việc này khiến người ta bị tìm ra và bị hại thường xuyên đến mức nào. Chúng tôi không tìm được số đếm tốt nào về tổn hại như thế. Còn một cách chữa bệnh được phép đến chậm bao nhiêu để ít người hơn phải chịu nguy cơ thì là chuyện giá trị.

::: check chk:f11-05-three-facts
Không thông tin nào trong ba thông tin ở báo cáo của Sweeney là bí mật. Vì sao chúng vẫn chỉ ra được một người?
:::

::: check chk:f11-05-box-of-two
Khi gộp mười năm vào một ô thì không người dân nào đứng một mình. Vì sao một ô có hai người vẫn là một vấn đề?
:::
