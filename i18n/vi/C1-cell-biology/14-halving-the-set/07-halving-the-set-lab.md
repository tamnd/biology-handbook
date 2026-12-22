---
title: Tự dựng lấy
source: content/C1-cell-biology/14-halving-the-set/07-halving-the-set-lab.md
source_hash: d020ca65
translator: agent:vi-c1-14
reviewed_by: ""
---

Bạn không thể xem giảm phân của chính mình, nhưng bạn có thể dựng nó. Các hạt cườm làm nhiễm sắc thể, và một đồng xu làm sự lựa chọn mà mỗi cặp tự quyết lấy. Từ vài lần tung bạn có được chính hai sự trộn mà một tế bào thật dùng, và bạn có thể đếm các giao tử bạn tạo ra.

## Hạt cườm và đồng xu

Mỗi nhiễm sắc thể ở đây là một chuỗi hạt cườm. Một cặp tương đồng là hai chuỗi cùng độ dài, mỗi chuỗi một trong hai màu, chẳng hạn đỏ cho mẹ và xanh cho cha. Đồng xu đại diện cho sự xếp hàng: nó quyết định thành viên nào của một cặp hướng về đỉnh của tế bào.

::: lab lab:bead-meiosis (Tạo giao tử bằng hạt cườm và đồng xu) {kind=home kit=kitchen number=45 hazard=0 minutes=45 days=1 replicates=10 people=none organisms="homo-sapiens" control="a run with no crossing over, to see the line-up alone"}
*Câu hỏi.* Bạn có thể tạo bao nhiêu giao tử khác nhau từ một tế bào có vài cặp nhiễm sắc thể? Trao đổi chéo thêm vào điều gì?

*Dự đoán của bạn.* Với một tế bào có 3 cặp, hãy viết ra bao nhiêu giao tử khác nhau bạn trông đợi từ riêng sự xếp hàng, trước khi bạn bắt đầu.

::: safety
Bài thực hành này không có nguy cơ. Hạt cườm nhỏ có thể bị nuốt: hãy giữ chúng tránh xa trẻ nhỏ và vật nuôi. Dọn chúng khỏi sàn khi bạn xong.
:::

*Bạn cần.* Từ nhà bếp hoặc một hộp đồ thủ công: hạt cườm hoặc đậu khô hai màu, dây hoặc cây chùi ống, một đồng xu, và giấy để ghi. Hãy dùng ba độ dài dây để ba cặp dễ phân biệt.

*Các bước.*

1. Dựng 3 cặp. Với mỗi cặp hãy làm hai chuỗi cùng độ dài, một chuỗi toàn đỏ và một chuỗi toàn xanh. Đây là tế bào sau khi DNA đã được sao chép, vẽ dưới dạng các chuỗi đơn tạm thời.
2. Đặt 3 cặp thành một hàng. Với mỗi cặp, hãy tung đồng xu. Mặt ngửa nghĩa là thành viên đỏ hướng về đỉnh; mặt sấp nghĩa là thành viên xanh hướng về đỉnh. Hãy viết ra ba kết quả.
3. Đọc giao tử ở đỉnh: ba thành viên giờ đang hướng về đỉnh, theo màu. Đây là một giao tử từ riêng sự xếp hàng.
4. Làm các bước 2 và 3 mười lần, tung mới mỗi lần. Hãy viết ra mỗi giao tử dưới dạng một chuỗi ba màu, chẳng hạn đỏ-xanh-đỏ.
5. Bây giờ thêm trao đổi chéo. Trước khi bạn đọc một giao tử, hãy chọn một cặp và đổi các hạt cườm của phần ba dưới giữa chuỗi đỏ và chuỗi xanh của nó. Thành viên giờ một phần đỏ và một phần xanh. Hãy đọc lại giao tử.

*Phân tích.* Từ bước 4, hãy đếm bao nhiêu giao tử khác nhau bạn có được trong mười lần tung, và so với con số bạn đã dự đoán. Hãy liệt kê mọi giao tử mà sự xếp hàng về nguyên tắc có thể tạo ra, và kiểm tra phép đếm của bạn với $2^3$. Từ bước 5, hãy ghi nhận sự đổi chỗ tạo ra các giao tử mà không sự xếp hàng đơn thuần nào có thể cho.

*Điều gì có thể sai.* Mười lần tung sẽ không cho thấy cả tám sự xếp hàng, và một số sẽ lặp lại. Đó chính là điểm mấu chốt: sự ngẫu nhiên không lấp đầy mọi ô trong vài lần thử. Một tế bào thật có 23 cặp, không phải 3, nên số sự xếp hàng của nó vượt xa bất cứ thứ gì bạn có thể liệt kê bằng tay.

*Dọn dẹp.* Hãy tháo các chuỗi ra và giữ các hạt cườm cho lần sau.

*Tiếp theo.* Hãy thêm một cặp thứ tư và một cặp thứ năm. Mỗi cặp mới làm gấp đôi số sự xếp hàng. Bạn sẽ cần bao nhiêu cặp để vượt một triệu giao tử?
:::

@fig:bead-model cho thấy cách bố trí và một lần tung.

::: figure fig:bead-model {fig=c1-14-bead-model width=0.85 alt="Ba chuỗi hạt cườm theo cặp, một đỏ dài và xanh dài, một cặp trung bình và một cặp ngắn, đặt thành một hàng. Một đồng xu bên cạnh mỗi cặp cho thấy ngửa hoặc sấp. Phía trên, ba thành viên được các đồng xu chọn tạo thành một giao tử, với một chuỗi vẽ một phần đỏ và một phần xanh để cho thấy một sự đổi chỗ."}
Mô hình hạt cườm của @lab:bead-meiosis. Mỗi đồng xu định thành viên nào của một cặp đi vào giao tử. Chuỗi màu từng phần cho thấy một lần trao đổi chéo. Không theo tỷ lệ.
:::

## Một mô hình tung thay bạn

Một đồng xu thì chậm. Mô phỏng tung cho cả một tế bào gồm 23 cặp, lặp đi lặp lại nhiều lần, và đếm.

::: simulation sim:assort (Chia các cặp vào các giao tử) {sim=assort}
Chương trình xếp hàng 23 cặp, tung một lựa chọn công bằng cho mỗi cặp, và đọc ra một giao tử, như trong bài thực hành hạt cườm nhưng cho cả 23 cặp cùng lúc. Chạy nó nhiều lần và nó đếm bao nhiêu giao tử lặp lại. Với $2^{23}$ sự xếp hàng có thể, các lần lặp là hiếm cho tới khi lần chạy đủ dài, điều này cho thấy con số đó lớn ra sao. Bật trao đổi chéo lên, và mỗi nhiễm sắc thể trở thành một tấm chắp vá, nên ngay cả hai sự xếp hàng giống hệt cũng cho các giao tử khác nhau. Thay đổi số cặp và xem số giao tử có thể tăng lên như một lũy thừa của hai.
:::

::: check chk:ten-throws
Trong bài thực hành bạn đã tạo mười giao tử từ 3 cặp bằng các lần tung đồng xu. Sự xếp hàng có thể tạo tất cả tám giao tử khác nhau. Có khả năng mười lần tung của bạn cho cả tám không? Hãy nói vì sao có hoặc vì sao không.
:::
