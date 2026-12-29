---
title: Nhiều thứ cùng lúc, qua các thang kích thước
source: content/F6-programming-for-biologists/05-many-things/07-many-things-across-scales.md
source_hash: "d3ddb1a1"
translator: agent:f6-ch05
reviewed_by: ""
---

Một hàng, một tấm thẻ và một chiếc hộp nhiều ngăn sắp xếp mọi thứ trên giấy cũng tốt như trong máy, từ một ô vuông bằng dây cho tới cả khu rừng.

**Một ô vuông bằng dây.** Ở vùng đất dương rung, \qty{1}{m^2} có trung bình 4,375 loài, và 240 ô như thế có 27 loài [@gleason1922]. Trong chương trình, bảng ấy là một slice gồm 19 struct nhỏ. Sổ ghi dài ra nhanh, còn map lớn lên chậm: 1 050 dòng ghi, và 27 hàng.

**Một đàn chim.** Bảng chim cánh cụt gần Trạm Palmer có 344 hàng và 17 cột [@horst2020]. Viết thành một slice gồm các struct, nó là một hàng 344 chiếc hộp, mỗi hộp có 17 phần. Chương 7, Tệp và bảng, đọc nó từ một tệp, kể cả những ô trống của nó.

**Một khu rừng nửa km².** Trên một hòn đảo ở Panama, người ta đếm mọi cây gỗ có thân dày ít nhất \qty{10}{cm} trong 50 ô đất, mỗi ô \qty{10000}{m^2}. Một ô như thế là một hecta. Một hecta có trung bình 91 loài, và cả năm mươi hecta có 225 loài [@condit2002]. Từ hai số ấy, độ dốc là 0,23, nhỏ hơn một chút so với cây cỏ của Gleason. Cây gỗ không phải cây cỏ, nên bạn không nên chờ đợi cùng một con số.

**Côn trùng của một khu rừng.** Trong một khu rừng khác ở Panama, người ta tìm trên \qty{4800}{m^2}, từ mặt đất lên tới tán cây, và thấy 6 144 loài côn trùng và các động vật chân khớp khác. Cho cả khu rừng rộng \qty{60}{km^2}, họ ước tính khoảng 25 000 loài [@basset2012]. Diện tích lớn gấp 12 500 lần, còn số loài gấp khoảng bốn lần. Con số cho cả khu rừng là một ước tính.

**Nhiều nghiên cứu.** Năm 2006, một nhóm gộp 794 đường cong như thế lại với nhau, từ nhiều nhóm sinh vật. Độ dốc phụ thuộc vào thang diện tích, vào vĩ độ, và vào cách đặt các ô vuông, lồng vào nhau hay tách rời nhau [@drakare2006]. Vậy không có một con số duy nhất để học thuộc. Độ dốc thuộc về một nơi, một nhóm sinh vật, một khoảng diện tích và một phương pháp.

Điều không đổi qua mọi thang là việc ghi sổ. Ai đó đã quyết định một hàng là gì: một ô vuông, một con chim, hay một hecta. Ai đó đã ghi mỗi loại dưới đúng một cái tên. Nếu hai quyết định ấy dở, không chương trình nào sửa được.
