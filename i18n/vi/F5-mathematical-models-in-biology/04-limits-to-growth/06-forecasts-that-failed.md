---
title: Những dự báo thất bại
source: content/F5-mathematical-models-in-biology/04-limits-to-growth/06-forecasts-that-failed.md
source_hash: "97096873"
translator: agent:f5-ch04
reviewed_by: ""
---

Năm 1845, một giáo viên toán ở Brussels viết ra số người lớn nhất mà nước Bỉ có thể nuôi được mãi mãi: 6,6 triệu. Ngày nay có gần gấp đôi số ấy đang sống ở đó.

## Ba mức trần cho một đất nước

Người giáo viên ấy là Pierre-François Verhulst. Verhulst đã đọc Malthus, người lo sợ một dân số cứ nhân đôi trong khi thức ăn thì không [@malthus1798]. Câu trả lời tới trong một bài báo ngắn năm 1838: tăng trưởng gặp một sức cản, và sức cản ấy lớn lên theo đám đông [@verhulst1838]. Đó là lần đầu phương trình của ta được in ra. Bài thứ hai đặt tên cho đường cong, *logistique*, và dùng ba lần đếm để tính mức trần [@verhulst1845]. Hai năm sau, Verhulst đổi số hạng sức cản và làm lại một lần nữa [@verhulst1847].

| Năm của bài báo | Quy luật | Mức trần cho nước Bỉ |
|---|---|---|
| 1838 | logistic | 8,4 triệu (Nicolas Bacaër tính ra từ bảng của bài báo) |
| 1845 | logistic | 6,6 triệu |
| 1847 | một quy luật khác | 9,4 triệu |

Ba con số này tới từ một đất nước và gần như cùng những lần đếm [@bacaer2011]. Lúc ấy nước Bỉ có 4,8 triệu người. Mọi số liệu đều nằm xa trước chỗ uốn, và từ mục trước bạn đã biết điều đó làm gì với một mức trần. Năm 2024, đất nước này có 11,85 triệu người [@worldbankbel]. Không mức trần nào trong ba mức đứng vững.

## Đường cong năm 1920

Rồi phương trình bị quên lãng trong phần lớn một thế kỉ. Năm 1920, Raymond Pearl và Lowell Reed tìm lại được nó mà không biết tới Verhulst [@pearlreed1920]. Họ vẽ đường cong qua ba lần đếm dân số Hoa Kỳ, các năm 1790, 1850 và 1910. Nó cũng đi sát mười lần đếm ở giữa. Mức trần tính ra là 197 triệu (@fig:f5-04-census). Điểm uốn rơi vào năm 1914, nên có vẻ như đất nước đã qua lúc tăng nhanh nhất.

::: figure fig:f5-04-census {fig=f5-04-census width=1 alt="Một đồ thị số dân Hoa Kỳ tính bằng triệu người, từ 0 tới 350, theo các năm 1780 tới 2030. Mười ba chấm đặc, từ 3,9 năm 1790 tới 92 năm 1910, nằm trên một đường cong chữ S. Đường cong đi tiếp bằng đường đứt nét và nằm ngang dần dưới một đường mảnh ở 197 triệu, mức trần của năm 1920. Các chấm rỗng sau năm 1910 nằm trên đường đứt nét cho tới năm 1950, ở 151 triệu, rồi vượt lên trên nó tới 329 triệu năm 2020."}
Dân số Hoa Kỳ (48 bang và thủ đô) và đường cong năm 1920. Các chấm đặc là những lần đếm mà Pearl và Reed có trong tay, các chấm rỗng tới sau. Cho tới năm 1950, dự báo đứng vững. Rồi số dân xuyên qua mức trần.
:::

Năm 1930, dự báo là 122,4 triệu, và cuộc tổng điều tra dân số đếm được 122,8. Năm 1950 là 148,7 so với 150,7. Trong ba mươi năm, dự báo lệch không quá 4 phần trăm. Năm 1960, số đếm nằm cao hơn đường cong 12 phần trăm. Năm 1970, nó vượt mức trần. Năm 2020, nó là 329 triệu, cao hơn dự báo 73 phần trăm [@wikistates].

::: example ex:f5-04-turning-year (Điểm uốn năm 1914)
Hãy đếm theo triệu người và theo số năm kể từ 1790. Đường cong có $r = \qty{0.0313}{yr^{-1}}$, $K = 197.3$ và $N_0 = 3.93$. Theo @eq:f5-04-half-time, một nửa mức trần tới sau
$$ t_{1/2} = \frac{1}{r} \ln \frac{K - N_0}{N_0} = \qty{124}{yr}. $$
Vậy mô hình đặt chỗ uốn vào năm $1790 + 124 = 1914$, đúng như bài báo nói. Số chỗ trống cho mỗi người là 49 vào năm 1790 và 1,1 vào năm 1910. Các lần đếm mới tới được giữa đường cong, không xa hơn.
:::

## Sai ở đâu

Phép tính đúng, và sự khớp cũng đúng. Rắc rối nằm trong một chữ cái nhỏ. Phương trình coi $K$ là hằng số. Nhưng $K$ được làm từ số sinh, số chết và những gì chen chúc gây ra cho chúng. Những thứ này phụ thuộc vào nông nghiệp, y học, luật pháp và những gì người ta muốn từ đời mình, và tất cả đều thay đổi sau năm 1920.

Pearl và Reed biết điều đó. Họ gọi đường cong của mình là "một phép gần đúng thô ban đầu". Trong một ghi chú, họ nói rằng nó chỉ đúng nếu cách sống và cách làm ruộng không đổi [@pearlreed1920]. Về sau, đường cong được ca ngợi như một định luật của tăng trưởng, và cuộc tranh luận về nó đã góp phần tạo nên khoa học về quần thể [@kingsland1982].

Trong ba mươi năm sau 1920, mỗi cuộc tổng điều tra dân số dường như lại xác nhận định luật. Nhưng một dự báo đúng cho tới lúc này là một sự khớp với nhiều chấm hơn. Nó cũng không phải là một chứng minh.

## Ba câu hỏi cho mỗi mức trần

Khi gặp một đường cong chữ S có mức trần, cho một đàn cá, một thành phố hay một món đồ mới, hãy hỏi:

1. Số liệu có đi qua chỗ uốn chưa? Nếu chưa, mức trần chỉ là một phỏng đoán.
2. Chen chúc ở đây là gì, và có ai thử nó bằng cách thay đổi điều kiện chưa?
3. Liệu $r$ và $K$ có giữ nguyên trong suốt thời gian mà dự báo chạy không?

Với nấm men, bạn trả lời được "có" cho cả ba câu. Lượt nuôi đã trọn vẹn, chất lỏng đã được thay trong một thí nghiệm, và một ngày trong cùng một bình là ngắn. Với đất nước năm 1920, bạn không trả lời "có" được câu nào. Vậy cùng một phương trình là mô hình tốt của cái này và là nhà tiên tri tồi của cái kia. Một mô hình đúng hay sai là đối với một mục đích, như Chương 1 đã nói.

::: check chk:f5-04-belgium
Verhulst dùng các lần đếm 3,6, 4,2 và 4,8 triệu. Trong mỗi quãng mười lăm năm, nước Bỉ tăng thêm bao nhiêu? Vì sao những con số như vậy hầu như không cho biết tăng trưởng sẽ kết thúc ở đâu?
:::
