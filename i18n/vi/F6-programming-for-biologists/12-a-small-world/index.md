---
title: Một thế giới nhỏ
source: content/F6-programming-for-biologists/12-a-small-world/index.md
source_hash: "bf47a184"
translator: agent:f6-ch12
reviewed_by: ""
---

::: figure fig:f6-12-opening-plate {fig=f6-12-opening-plate width=1 alt="Một con thằn lằn xanh và đen nhìn từ trên xuống. Da nó là một mạng vảy nhỏ xếp thành hoa văn như mê cung. Bên dưới là hai mảnh da phóng to. Ở mảnh thứ nhất, một vảy xanh có khung bao quanh, và năm trong sáu vảy hàng xóm của nó màu xanh. Ở mảnh thứ hai, vảy trong khung có màu đen."}
Một con thằn lằn đốm, và một chiếc vảy của nó. Xác suất để một vảy đổi màu phụ thuộc vào các màu xung quanh. Một chương trình với một quy tắc đã tạo ra hoa văn trong hình vẽ này.
:::

Thằn lằn đốm *Timon lepidus* khi còn non có màu nâu với những đốm trắng. Khi nó lớn lên, mỗi vảy chuyển thành xanh hoặc đen, rồi một chuyện lạ kéo dài nhiều năm: thỉnh thoảng một vảy riêng lẻ lại lật từ màu này sang màu kia [@fofonjka2021]. Cuối cùng, tấm lưng trông như một mê cung xanh và đen.

Các nhà nghiên cứu quét da của những con thằn lằn đang lớn hết lần này đến lần khác, khoảng 2 000 vảy trên mỗi con trong hai con vật [@jahanbakhsh2022]. Một vảy có bao nhiêu hàng xóm cùng màu với nó? Càng nhiều thì xác suất để vảy ấy lật màu càng cao, như trong @fig:f6-12-opening-plate.

Không vảy nào có bản thiết kế của mê cung. Một quy tắc cho một vảy, được mọi vảy làm theo, hết bước này đến bước khác, cho ra một hoa văn không nằm trong dòng nào của quy tắc.

Bạn có thể dựng một thế giới như thế từ những hàng ô, vòng lặp, hàm và xúc xắc. Trong chương này, các ô vuông sống rồi chết, ốc gặm tảo, và các bản sao của một gene mất đi do ngẫu nhiên. Bạn cũng sẽ viết ra một quy tắc mà mình không hề định viết, và học cách tìm ra nó. Cuối chương là câu hỏi khó: khi một thế giới nhỏ trông giống sự sống, nó đã cho bạn biết gì về sự sống?

## Mục tiêu

Sau chương này bạn có thể:

- viết một quy tắc cho một ô vuông hay một con vật, và để chương trình thực hiện nó cho tất cả;
- lưu một lưới ô thành một slice gồm các hàng, và viết một hàm thuộc về một kiểu;
- so một thế giới của các tác tử với một ước lượng tính bằng tay;
- giải thích vì sao tỉ lệ của một biến thể gene không tạo ra khác biệt lại trôi đi, và vì sao trung bình của nó giữ nguyên;
- tìm ra một quy tắc mà không ai định viết;
- nói được một thế giới nhỏ có thể cho biết gì về thế giới sống, và không thể cho biết gì.

## Bạn đã sẵn sàng chưa?

Đáp án ở phần đầu của lời giải.

::: check chk:f6-12-ready
1. Với hai slice, sau lệnh `clean := raw` thì có bao nhiêu hàng ô? (Chương 5, Nhiều thứ cùng lúc.)
2. Lần thứ hai, bạn đưa gì vào `rand.New(rand.NewPCG(seed, 1))` để lại nhận được đúng những số ấy? (Chương 11, Xúc xắc.)
3. Một đáp số đã biết có ích gì khi bạn kiểm thử một hàm? (Chương 6, Kiểm thử.)
4. Một hàm như `func isHeavy(massGrams float64) bool` trả về cái gì? (Chương 4, Hàm.)
5. Bạn lấy một mẫu 20 hạt từ một ngăn kéo có một phần tư số hạt màu đỏ. Bạn chờ đợi bao nhiêu hạt đỏ, và có phải lần nào cũng được đúng số ấy không? (Tập F4, Chương 5.)
:::

## Bản đồ của chương

@fig:f6-12-chapter-map cho thấy đường đi.

::: figure fig:f6-12-chapter-map {fig=f6-12-chapter-map width=1 alt="Một con đường uốn lượn với sáu trạm: một ô vuông cùng các ô hàng xóm, một tàu lượn, một con ốc trên các ô xanh, các hàng chữ cái, một hình lệch trong lưới ô, và một dấu hỏi giữa một lưới ô và một mảng vảy."}
Sáu trạm là các mục từ @sec:a-rule-for-one-square đến @sec:what-a-small-world-can-tell.
:::

## Dự đoán

Hãy viết câu trả lời ra giấy, và giữ tờ giấy tới cuối chương.

1. Hai mươi con ốc bò trên một tấm kính có 400 ô. Mỗi giờ, một con ốc sang một ô cạnh ô của nó và ăn sạch ô ấy nếu ô có màu xanh. Một ô trống có xác suất 5 phần trăm để xanh trở lại một giờ sau. Sau nhiều giờ, bao nhiêu phần của tấm kính có màu xanh?
2. Một quần thể có 12 bản sao của một gene. Ở mỗi thế hệ, 12 bản sao mới được tạo ra, mỗi bản từ một bản cũ được lấy ngẫu nhiên. Không bản nào tốt hơn bản nào. Sau 1 000 thế hệ, mọi bản sao bắt nguồn từ bao nhiêu bản trong 12 bản ban đầu?

Câu trả lời nằm ở @sec:agents-that-walk-and-eat và @sec:a-gene-in-a-small-world.
