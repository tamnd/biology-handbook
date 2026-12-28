---
title: Khoảng tin cậy
source: content/F4-experiments-and-statistics/08-how-sure-are-you/03-the-confidence-interval.md
source_hash: 17e26e68
translator: agent:f4-ch08
reviewed_by: ""
---

Sai số chuẩn là một con số đơn cho sự lung lay của trung bình. Người đọc muốn hơn thế: một khoảng mà, nhiều khả năng, chứa trung bình thật. Khoảng đó là **khoảng tin cậy**, và bạn dựng nó từ trung bình và sai số chuẩn trong một bước.

::: definition def:f4-08-confidence-interval (Khoảng tin cậy của một trung bình)
Một **khoảng tin cậy** cho một trung bình là một khoảng dựng quanh trung bình mẫu sao cho, qua nhiều mẫu lặp lại, một phần đã nêu của các khoảng như vậy chứa trung bình thật. Khoảng 95 phần trăm vươn khoảng hai sai số chuẩn mỗi bên quanh trung bình,
$$\bar{x} \pm t\,\mathrm{SE},$$
trong đó hệ số nhân $t$ gần 2 với một mẫu vừa và lớn hơn một chút với một mẫu nhỏ. Con số 95 là mức tin cậy, phần dài hạn của các khoảng như vậy bắt được trung bình thật.
:::

Công thức thì ngắn. Lấy trung bình mẫu $\bar{x}$. Tính sai số chuẩn. Vươn khoảng hai sai số chuẩn mỗi bên. Hệ số nhân không đúng bằng 2, vì bản thân sai số chuẩn là một ước đoán từ mẫu, nên bạn trả một khoản phạt nhỏ mà lớn hơn khi mẫu nhỏ. Khoản phạt đến từ một dạng gọi là phân bố t, mà bạn có thể đọc từ một bảng hoặc để phần mềm cho bạn. Với một mẫu khoảng 30 trở lên, hệ số nhân gần 2, và hai sai số chuẩn mỗi bên là một quy tắc kinh nghiệm vững.

::: example ex:f4-08-build-interval (Khoảng cho các lá)
Bốn mươi lá có trung bình \qty{6.2}{cm}. Giả sử độ lệch chuẩn của chúng là \qty{1.3}{cm}. Căn của bốn mươi là khoảng 6,3, nên sai số chuẩn là $\qty{1.3}{cm} / 6.3 = \qty{0.21}{cm}$. Hệ số nhân cho bốn mươi đơn vị là khoảng 2,0, nên khoảng vươn $2.0 \times \qty{0.21}{cm} = \qty{0.42}{cm}$ mỗi bên. Khoảng tin cậy 95 phần trăm cho chiều dài lá trung bình chạy từ \qty{5.8}{cm} đến \qty{6.6}{cm}. Bạn báo cáo trung bình là \qty{6.2}{cm}, khoảng tin cậy 95 phần trăm \qty{5.8}{cm} đến \qty{6.6}{cm}.
:::

Ba thứ làm thay đổi bề rộng của khoảng, và cả ba đều đã trong tay bạn. Một độ tản lớn hơn trong dữ liệu làm nó rộng ra, qua $s$. Một mẫu lớn hơn làm nó hẹp lại, qua căn của $n$ trong sai số chuẩn. Và một mức tin cậy cao hơn, như 99 phần trăm thay vì 95, làm nó rộng ra, vì bắt được trung bình thật thường xuyên hơn nghĩa là quăng một cái lưới rộng hơn. Không có bữa trưa miễn phí: bạn có thể chắc hơn hoặc chính xác hơn, nhưng để mua cả hai bạn phải thu thập thêm đơn vị.

::: check chk:f4-08-build-it
Một mẫu 36 con ốc có bề rộng vỏ trung bình \qty{12.0}{mm} và độ lệch chuẩn \qty{3.0}{mm}. Hãy tính sai số chuẩn, rồi khoảng tin cậy 95 phần trăm cho trung bình, dùng hệ số nhân 2,0. Viết kết quả thành một trung bình với khoảng của nó.
:::

Một khoảng hẹp và một khoảng rộng nói cho người đọc những điều khác nhau, và cả hai đều trung thực. Một khoảng hẹp nói trung bình được ghim chặt, hoặc vì dữ liệu biến thiên ít hoặc vì mẫu lớn. Một khoảng rộng nói trung bình có thể nằm bất cứ đâu trong một dải rộng, nên người đọc không nên dựa vào con số chính xác. Bề rộng là một phần của kết quả ngang với chính trung bình, đó là vì sao một trung bình báo cáo mà không có khoảng chỉ là nửa kết quả. Phần sau nói, một cách cẩn thận, khoảng khẳng định gì và không khẳng định gì, vì lời lẽ làm vấp cả những người cẩn thận.
