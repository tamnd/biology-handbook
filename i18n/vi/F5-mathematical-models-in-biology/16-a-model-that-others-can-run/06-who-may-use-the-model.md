---
title: Ai được dùng mô hình?
source: content/F5-mathematical-models-in-biology/16-a-model-that-others-can-run/06-who-may-use-the-model.md
source_hash: "dcfd6f1f"
translator: agent:f5-ch16
reviewed_by: ""
---

Bạn tìm thấy một mô hình về đàn ong mật trên trang của một phòng thí nghiệm. Nó chạy được. Bạn muốn thêm một mùa xuân lạnh, in đường cong mới trong luận văn và đặt tệp lên trang của mình. Trên trang kia không có lời nào nói bạn có được phép không. Bạn nghĩ sao: im lặng có phải là đồng ý không?

Im lặng là không. Ở phần lớn các nước, một bài viết, một hình vẽ hay một chương trình thuộc về các tác giả từ lúc họ viết ra nó. Họ không cần nói điều ấy. Không có giấy phép thì không ai khác được phép sửa một chương trình hay chuyển nó cho người khác [@choosealicense; @morin2012]. Có lẽ các tác giả của mô hình ong đặt nó lên trang *chính là để* bạn dùng. Nhưng họ chưa nói ra, và bạn phải viết thư cho họ.

## Đồng ý từ trước

::: definition def:f5-16-open-licence (Giấy phép mở) {lean="none: this is a definition in words of a permission; there is no statement to prove"}
**Giấy phép mở** là một văn bản trong đó người sở hữu một tác phẩm cho phép tất cả mọi người, từ trước, được dùng nó, sửa nó và chuyển nó đi. Văn bản nêu rõ các điều kiện.
:::

Bạn không phải viết văn bản ấy. Một giấy phép quen thuộc tốt hơn một giấy phép tự nghĩ ra [@morin2012]. Câu hỏi chỉ là bạn muốn những điều kiện nào.

| Giấy phép | Người khác được | Điều kiện | Dùng cho |
| --- | --- | --- | --- |
| CC0 | làm mọi thứ | không có | dữ liệu, mô hình nhỏ |
| CC BY | chép, sửa, bán | nêu tên tác giả | bài viết, hình, dữ liệu |
| CC BY-SA | chép, sửa, bán | nêu tên tác giả, và chuyển bản đã sửa đi với cùng điều khoản | bài viết, hình |
| loại rộng rãi, như MIT | chép, sửa, bán | giữ lời ghi của tác giả | chương trình |
| loại copyleft, như GPL | chép, sửa, bán | chuyển bản đã sửa đi với cùng điều khoản, kèm mã nguồn | chương trình |
| CC BY-ND | chép, nhưng không được sửa | nêu tên tác giả | không mở theo nghĩa ở trên |
| không có | đọc, và hỏi | | |

: Những giấy phép thường gặp và điều chúng đòi hỏi, rút gọn rất nhiều [@creativecommons; @morin2012]. Hãy đọc chính giấy phép trước khi dùng; luật mỗi nước một khác. {#tbl:f5-16-licences}

Các mô hình trong BioModels theo CC0 [@malik2020]. Tệp hướng dương của chương này cũng vậy. Có một lí do thực tế. Người ghép 40 mô hình nhỏ thành một mô hình lớn nếu không sẽ cần một danh sách 40 cái tên và điều kiện, và chỉ một mô hình cấm sửa là đủ chặn cả khối.

CC0 có nghĩa là bạn không cần nêu tên ai không? Khi ấy luật không đòi gì, nhưng khoa học tốt vẫn đòi. Bạn trích dẫn Reed và Holland dù không ai kiện được bạn, vì người đọc phải biết các con số từ đâu đến. Giấy phép định đoạt bạn được làm gì, còn trích dẫn định đoạt bạn cảm ơn ai và tin ai.

## Bạn đã dùng cái nào?

Bạn chạy mô hình ong vào tháng Ba. Đến tháng Sáu các tác giả sửa một lỗi và đặt tệp mới vào chỗ tệp cũ, vẫn dưới tên ấy. Đến tháng Chín có người làm lại việc của bạn với tệp mới và được một đường cong khác. Không ai tìm ra được chuyện gì đã xảy ra.

Vì thế mỗi trạng thái công khai của một mô hình được mang một con số, gọi là *phiên bản*. Theo một lệ thường gặp, con số có hai phần. Phần đầu thay đổi nghĩa là kết quả thay đổi: `1.0` thành `2.0`. Phần sau thay đổi nghĩa là kết quả không đổi, vì chỉ sửa một lời chú thích hay một cái tên: `1.0` thành `1.1`. Các phiên bản cũ ở yên tại chỗ. Và trong bài của mình, bạn viết "phiên bản `1.0`" chứ không viết "mô hình của nhóm ong". Những chương trình giữ hộ bạn mọi trạng thái của một tệp làm việc [[version-control>|quản lí phiên bản]], và Tập F6 dạy một chương trình như thế.

## Điều gì bạn không được đem cho

Có những dữ liệu không được đi xa. Chiều cao của hướng dương không hại ai. Hồ sơ của người bệnh thì có thể, ngay cả khi không ghi tên, khi một bệnh hiếm hay một làng nhỏ làm lộ ra một người. Tập F1 có các quy tắc về [[informed-consent>|chấp thuận tham gia nghiên cứu]]. Trong trường hợp ấy bạn vẫn trao lại được mô hình: hãy công bố các phương trình, các tham số và một ví dụ với dữ liệu bịa, có ghi rõ là bịa. Rồi nói ai giữ dữ liệu thật và hỏi xin bằng cách nào. Người lạ có thể thử chương trình của bạn với ví dụ, và các giá trị kiểm tra thuộc về ví dụ ấy.

::: check chk:f5-16-silence
Một người bạn công bố một mô hình với câu "ai cũng được dùng miễn phí". Câu ấy tốt ở chỗ nào, và điều gì vẫn chưa rõ?
:::

::: check chk:f5-16-new-number
Cây hướng dương của bạn đã ra mắt với phiên bản `1.0`. Bạn (a) sửa một lỗi chính tả trong lời chú thích, (b) đổi $H$ từ 254,5 thành 261, (c) thêm một giá trị kiểm tra thứ hai. Mỗi thay đổi được mang số phiên bản mới nào?
:::

Giờ bạn đã biết các phần của một gói tốt. Đến lúc tự đóng một gói.
