---
title: Hình vẽ của dữ liệu qua các thang bậc
source: content/F6-programming-for-biologists/10-pictures-of-data/08-pictures-of-data-across-scales.md
source_hash: "1a47f2ef"
translator: agent:f6-ch10
reviewed_by: ""
---

Hàm `place` không biết vật mà nó vẽ lớn đến đâu. Đưa cho nó một ribôxôm hay một hành tinh, nó vẫn đi đúng phần quãng đường ấy. Đây là phép tính cho những bức hình rộng 100 mm.

| Vật | Chiều dài của nó | 1 mm trên trang thay cho | Bức hình |
| --- | --- | --- | --- |
| một ribôxôm, cỗ máy dựng nên protein [@milo2015] | 25 nm | 0,25 nm | lớn gấp 4 triệu lần |
| một tế bào *Escherichia coli* [@volkmer2011] | 3,9 µm | 39 nm | lớn gấp khoảng 26 000 lần |
| cánh chèo trung bình của chim cánh cụt Gentoo [@gorman2014] | 217 mm | 2,17 mm | nhỏ hơn một nửa một chút |
| một vòng quanh Trái Đất, cho bản đồ của các loài chim di cư | 40 000 km | 400 km | nhỏ hơn 400 triệu lần |

Chỉ có `lo` và `hi` thay đổi. Vì thế, hình vẽ của một sinh vật cần có một thanh tỉ lệ bên cạnh, ghi chiều dài và đơn vị: bản thân bức hình không cho thấy kích thước của nó.

Một chiều dài trên trang cũng có thể thay cho một thứ không có chiều dài. Bộ gene của phage lambda có 48 502 chữ cái [@sanger1982]. Trên 100 mm, mỗi milimét phải chứa 485 chữ. Không máy in nào cho thấy được từng chữ, nên hình vẽ của một bộ gene cho thấy một bản tóm tắt: một điểm cho số trung bình của một đoạn, như ở Chương 8, Trình tự.

::: check chk:f6-10-scale-bar
Trên trang sách, một bức hình của *Escherichia coli* rộng 100 mm và cho thấy một tế bào dài 3,9 µm từ đầu này đến đầu kia. Bạn muốn vẽ một thanh thay cho 1 µm. Trên trang, thanh ấy dài bao nhiêu?
:::
