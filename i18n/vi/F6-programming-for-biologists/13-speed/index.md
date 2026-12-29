---
title: Tốc độ
source: content/F6-programming-for-biologists/13-speed/index.md
source_hash: "33bcf26a"
translator: agent:f6-ch13
reviewed_by: ""
---

::: figure fig:f6-13-opening-plate {fig=f6-13-opening-plate width=1 alt="Một căn phòng ban đêm, ngoài cửa sổ có trăng. Ngọn đèn nhỏ soi một chiếc bàn có máy tính, màn hình hiện một chiếc đồng hồ cát. Một dải băng dài đầy chữ cái chạy từ màn hình qua mặt bàn, rủ xuống sàn thành nhiều nếp gấp. Bên cạnh, một người ngủ trên ghế. Bên phải là chiếc tủ có nhiều ngăn kéo nhỏ, một ngăn đang mở, bên trong có một tấm thẻ."}
Một chương trình đi dọc theo một hệ gene, từng chữ cái một, suốt cả đêm. Chiếc tủ bên phải giữ cũng những chữ cái ấy, xếp theo một trật tự khác. Chương này đi từ dải băng tới chiếc tủ.
:::

Một chiếc máy đã đọc DNA của phage lambda, một virus của vi khuẩn. Nó cho ra những đoạn đọc ngắn, mỗi đoạn 154 chữ cái, và không nói đoạn nào đến từ chỗ nào của hệ gene. Hệ gene có 48 502 chữ cái. Bạn có 1 000 đoạn đọc, và muốn tìm vị trí cho từng đoạn.

Thế là bạn viết đúng chương trình mà bạn sẽ làm bằng tay: lấy một mẩu của đoạn đọc, đặt nó vào đầu hệ gene, so, nhích đi một chữ cái, rồi so lại. Chương trình đúng. Trên máy tính của chúng tôi, nó cần khoảng nửa giây.

Rồi một đồng nghiệp hỏi cùng việc ấy với một vi khuẩn và một triệu đoạn đọc. Hệ gene dài hơn khoảng 96 lần, và số đoạn đọc nhiều hơn 1 000 lần. Bạn cho chương trình chạy và chờ. Bạn đi pha một tách trà. Bạn về nhà. Sáng hôm sau nó vẫn đang chạy.

Không có gì hỏng cả. Cùng một chương trình đúng, câu hỏi này mất nửa giây, câu hỏi kia mất cả đêm. Chương này hỏi vì sao, và nên làm gì. Bạn có cần một máy tính nhanh hơn không? Hay tám máy? Hay mã ngắn hơn? Hay chỉ cần tìm ở một chỗ khác, như trong chiếc tủ của @fig:f6-13-opening-plate?

Bạn sẽ thấy rằng công cụ đầu tiên là cây bút chì. Ai biết đếm bước thì trước khi bắt đầu đã biết nên chờ một phút hay một năm.

## Mục tiêu

Học xong chương này, bạn có thể:

- đếm số bước của một chương trình, và nói nó tăng ra sao khi dữ liệu tăng;
- thay việc đi dọc một danh sách bằng một *map* hoặc một danh sách đã xếp, và nói cái giá phải trả;
- đo từng phần của chương trình bằng đồng hồ và bằng một *benchmark*, trước khi sửa bất cứ thứ gì;
- chia việc cho các *goroutine* mà không đánh mất số đếm nào;
- quyết định khi nào một chương trình đã đủ nhanh.

## Bạn đã sẵn sàng chưa?

Đáp án nằm ở đầu phần lời giải.

::: check chk:f6-13-ready
1. `genome[4:7]` cho những chữ cái nào khi `genome` là `GATTACAGAT`? (Chương 5, Nhiều thứ cùng lúc.)
2. Trong `place, there := table[word]`, map cho một giá trị và một `bool`. `bool` ấy nói điều gì? (Chương 5, Nhiều thứ cùng lúc.)
3. Trình tự bổ sung đảo ngược của `GATTACA` là gì, và vì sao khi tìm một đoạn đọc ta cần đến nó? (Chương 8, Trình tự.)
4. Bạn kiểm thử một hàm thế nào khi không có chương trình nào khác làm cùng việc ấy? (Chương 6, Kiểm thử.)
5. Bạn đo một thứ mười lần và được mười giá trị. Hãy nêu hai con số bạn sẽ báo cáo. (Tập F4.)
:::

## Bản đồ của chương

@fig:f6-13-chapter-map cho thấy sáu trạm dừng.

::: figure fig:f6-13-chapter-map {fig=f6-13-chapter-map width=1 alt="Một con đường uốn lượn với sáu trạm có đánh số. Một, một từ ngắn trên một dải băng dài. Hai, năm chấm được nối với nhau bằng mọi đường có thể. Ba, một chiếc tủ có một ngăn kéo mở. Bốn, một chiếc đồng hồ phía trên một thanh có một phần dài. Năm, bốn dải băng nhỏ dẫn tới một chiếc hộp. Sáu, một lá cờ."}
Trạm 1 là @sec:a-program-that-runs-all-night, trạm 2 là @sec:count-the-steps-of-a-program, cứ thế cho tới @sec:fast-enough-to-stop. Hai trạm đầu tìm hiểu vì sao một chương trình chậm. Ba trạm tiếp theo làm nó nhanh hơn, và trạm cuối nói khi nào nên để nó yên.
:::

## Dự đoán

Hãy viết câu trả lời của bạn ra giấy.

1. Một chương trình so mỗi đoạn trong 1 000 đoạn đọc với mọi đoạn khác, rồi bạn đưa cho nó 2 000 đoạn. Thời gian tăng mấy lần?
2. Một chương trình đọc hai tệp, nối các dòng của hệ gene, lập một bảng 48 478 từ và tra 1 000 đoạn đọc. Trong bốn phần ấy, phần nào tốn nhiều thời gian nhất?
3. Bốn người làm cùng đếm một loại chữ cái và cộng vào một con số dùng chung. Tổng của họ quá nhỏ, đúng, hay quá lớn?

Câu trả lời nằm ở @sec:count-the-steps-of-a-program, @sec:measure-before-you-change và @sec:many-hands-at-once.
