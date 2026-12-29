---
title: Mô hình của riêng bạn
source: content/F5-mathematical-models-in-biology/01-what-a-model-is-for/07-your-own-model.md
source_hash: "60a21eb1"
translator: agent:f5-ch01
reviewed_by: ""
---

Bảy giờ sáng, mười người đứng xếp hàng ở tiệm bánh. Cứ năm phút lại có thêm sáu người đến, và trong thời gian ấy người bán phục vụ được bốn người. Khi có từ 15 người trở lên trong hàng, người mới đến nhìn hàng rồi bỏ đi. Hàng dài đến đâu?

@fig:f5-01-queue kể cùng câu chuyện ấy theo ba cách của chương này.

::: figure fig:f5-01-queue {fig=f5-01-queue width=1 alt="Một hàng người ở tiệm bánh. Khung a, hình phác: một ô tên là hàng với một mũi tên liền đi vào, tên là đến, một mũi tên liền đi ra, tên là phục vụ, và một mũi tên đứt nét có dấu trừ từ ô trở về mũi tên đi vào. Khung b, bảng: các bước 0 đến 6 với 10, 12, 14, 16, 12, 14, 16 người. Khung c, quy tắc: dưới 15, hàng kế tiếp bằng hàng cộng 6 trừ 4; từ 15 trở lên, hàng kế tiếp bằng hàng trừ 4."}
Một câu chuyện, ba mô hình: (a) một hình phác, (b) một bảng với bước năm phút, (c) một quy tắc. Tiệm bánh và các con số của nó là bịa ra.
:::

Hình phác có một ô, hai mũi tên liền và một mũi tên đứt nét có dấu trừ: hàng càng dài thì càng ít người vào hàng. Nó cho thấy ngay ai tác động lên ai, nhưng nó không nói được "16". Bảng thì nói được: hàng đi qua 10, 12, 14, 16, rồi lại 12, 14, 16 mãi như thế. Nhưng nó chỉ đúng cho tiệm bánh này vào buổi sáng này. Quy tắc nằm gọn trên một dòng và đúng cho mọi tiệm bánh kiểu này, và nó câm lặng cho đến khi có người chạy nó. Bây giờ đến lượt bạn.

:::: lab lab:f5-01-one-story-three-models (Một câu chuyện, ba mô hình) {kind=home kit=kitchen hazard=1 minutes=40 days=1 replicates=3 people=none organisms="none" control="một người bạn chưa nghe câu chuyện và kể lại nó từ hình phác"}
*Câu hỏi.* Mỗi mô hình trong ba mô hình của một câu chuyện giữ lại gì, và mỗi cái đánh mất gì?

*Dự đoán của bạn.* Hãy viết ra trong ba thứ, hình phác, bảng và quy tắc, thứ nào sẽ giúp một người bạn kể lại câu chuyện của bạn với ít lỗi nhất.

::: safety
Mọi việc diễn ra trên giấy, và không có gì phải vứt đi ngoài giấy. Đừng thử câu chuyện nồi sữa trên bếp thật, vì sữa nóng làm bỏng da.
:::

*Bạn cần.* Ba tờ giấy, một cây bút chì, một máy tính bỏ túi nếu bạn muốn, và một người bạn chưa đọc trang này.

*Chọn một câu chuyện.* Các con số là bịa ra.

- *Cái ao.* Một cái ao trong vườn chứa 300 lít nước. Đang là tháng nóng không mưa, và mỗi ngày 30 lít bốc hơi. Vào buổi tối nào nước còn dưới 200 lít, người làm vườn đổ thêm 100 lít.
- *Nồi sữa.* Sữa trên bếp đang ở 20 độ. Mỗi phút ngọn lửa làm nó nóng thêm 10 độ. Đến 100 độ thì nó trào. Người nấu nhìn vào nồi sau 3, 6 và 9 phút, và tắt lửa nếu sữa nóng hơn 80 độ.
- *Chuyện của bạn.* Hãy lấy một thứ bạn đã thấy thay đổi: một hàng người, một bồn tắm, lá trên bãi cỏ, một ống tiền tiết kiệm. Nó cần một hai con số thay đổi và ít nhất một tác động từ một con số lên một dòng.

*Các bước.*

1. Viết câu chuyện trong nhiều nhất ba câu. Gạch chân những danh từ bạn đếm hay đo được, và những động từ làm chúng thay đổi.
2. *Tờ thứ nhất, hình phác.* Vẽ một ô cho mỗi biến trạng thái, mũi tên liền cho các dòng, mũi tên đứt nét có dấu cho các tác động. Không dùng con số nào.
3. *Tờ thứ hai, bảng.* Chọn độ dài của một bước. Viết trạng thái đầu vào dòng thứ nhất và tính tay tám bước.
4. *Tờ thứ ba, quy tắc.* Viết một dòng biến mỗi dòng của bảng thành dòng kế tiếp. Liệt kê các tham số ở dưới, mỗi tham số kèm đơn vị.
5. Thử quy tắc. Đưa vào ba dòng đầu của bảng và xem các dòng sau có ra đúng không.
6. Chỉ đưa cho người bạn hình phác, và để bạn ấy kể câu chuyện cho bạn. Rồi đưa bảng, rồi đưa quy tắc. Mỗi lần hãy ghi lại điều gì bị sai.

*Từ các tờ giấy đến một câu trả lời.* Dưới mỗi tờ, hãy viết một câu hỏi mà bạn sẽ lấy tờ ấy ra trước tiên.

*Điều gì có thể sai.* Bạn của bạn có thể đã biết chuyện nồi sữa từ trong bếp, và khi ấy hình phác được khen vì công của căn bếp. Ba người bạn cho bạn biết nhiều hơn một.

::::

Hãy giữ hình phác lại. Ở cuối tập sách này bạn sẽ dựng một mô hình mà người khác chạy được, và nó bắt đầu bằng một tờ giấy như tờ này.

::: check chk:f5-01-the-faster-baker
Ở tiệm bánh của @fig:f5-01-queue, bây giờ người bán phục vụ 5 người trong năm phút và mọi thứ khác như cũ. Hãy tính hàng người trong mười bước. Hàng dài đến đâu, và người ta bỏ đi bao nhiêu lần?
:::
