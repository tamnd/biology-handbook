---
title: Nơi định luật dừng lại
source: content/M1-proteins-and-enzymes/11-measuring-speed/07-where-the-speed-law-ends.md
source_hash: "a1d829f9"
translator: agent:m1-ch11
reviewed_by: ""
---

Hãy trở lại bình cuối của thí nghiệm thứ hai. Nó chứa \qty{770}{mmol/L} sucrose. Đó là $0.770 \times 342 = 263$ gam trong mỗi lít, một thứ si rô loãng. Tốc độ của nó là 0,0630, còn bình có một nửa lượng đường cho 0,0750. Đường cong của định luật không bao giờ đi xuống. Vậy ở đây không phải các hằng số sai, mà là định luật.

Định luật được dựng trên vài giả định, và giả định nào cũng có thể vỡ. Khi một điểm rời khỏi đường cong, hãy tìm giả định đã vỡ.

## Dung dịch không còn là nước

Định luật coi như thêm cơ chất chỉ làm thay đổi cơ chất. Trong si rô thì không phải thế. Các phân tử trôi chậm hơn, và có ít nước hơn, mà enzyme lại cần nước để cắt đường. Michaelis và Menten thấy cùng sự sụt giảm ấy trong nhiều thí nghiệm. Hai người chỉ rút kết luận từ những dung dịch loãng hơn, và nói rõ như vậy. Ở những enzyme khác, một phân tử cơ chất thứ hai ngồi vào chỗ sai và chặn phân tử thứ nhất. Khi đó đường cong cũng đi xuống, vì một lí do khác. Đồ thị không cho bạn biết là lí do nào.

## Sản phẩm có mặt

Định luật như ta đã suy ra không có sản phẩm. Với tốc độ ban đầu thì điều đó đúng. Trong tế bào thì không: sản phẩm của một enzyme lúc nào cũng có mặt. Chúng có thể ngồi trong trung tâm hoạt động, như glucose và fructose đã làm ở @ev:m1-11-products-in-the-way. Chúng cũng có thể trở lại thành cơ chất. Khi phản ứng đã yên, tốc độ xuôi bằng tốc độ ngược, và tốc độ thực bằng không, dù còn bao nhiêu cơ chất (Chương 10, Enzyme tăng tốc phản ứng như thế nào). Khi đó @eq:m1-11-rate-law ở rất xa sự thật.

## Enzyme không hiếm

Nếu enzyme nhiều bằng cơ chất, chính enzyme dùng hết thứ nó cần.

::: example ex:m1-11-as-much-enzyme (Enzyme nhiều bằng cơ chất)
Lấy \qty{20}{µmol/L} enzyme, \qty{20}{µmol/L} cơ chất và $K_\mathrm{M}$ là \qty{20}{µmol/L}. Định luật nói rằng một nửa enzyme đang bận.

*Đếm lại.* Gọi $x$ là phức chất. Khi đó còn $20 - x$ enzyme tự do, và cơ chất cũng chỉ còn $20 - x$. Ở trạng thái ổn định, $(20 - x)(20 - x) = 20x$.

*Thử các giá trị.* Ở $x = 7.6$, vế trái là $12.4 \times 12.4 = 154$ và vế phải là $20 \times 7.6 = 152$. Thế là đủ gần.

*Đọc nó.* Phần đang bận là $7.6/20 = 0.38$, chứ không phải 0,5. Định luật cho số cao hơn khoảng một phần ba, vì nó coi toàn bộ cơ chất là tự do.
:::

Với enzyme ít hơn một nghìn lần, sai lầm ấy biến mất. Trong ống nghiệm bạn chọn được điều đó. Trong tế bào, có gì thì bạn phải nhận nấy.

## Enzyme đổi cách giữ

Một số enzyme có vài trung tâm hoạt động ảnh hưởng lẫn nhau, như bốn haem của haemoglobin (Chương 9, Haemoglobin đổi trạng thái). Đường cong của chúng có hình chữ S: nó bắt đầu thoai thoải, ngoặt lên, rồi đi ngang. Một hyperbol không khớp, và "nửa tốc độ" khi đó chỉ là một điểm trên đường cong chứ không còn là một tỉ số của các hằng số tốc độ. Chương 15, Bật và tắt enzyme, cho thấy một tế bào làm gì với đường cong như thế.

## Chỉ có một enzyme

Theo @est:m1-11-enzyme-in-the-flask, một lít dung dịch của năm 1913 chứa khoảng $1.6 \times 10^{-8} \times \const{N_A} = 10^{16}$ phân tử enzyme. Một tốc độ là trung bình của tất cả. Một phân tử thì làm gì?

Brian English và cộng sự giữ từng phân tử của một enzyme, β-galactosidase, tại chỗ dưới kính hiển vi. Họ cho nó một cơ chất có sản phẩm phát sáng, và đếm từng ánh loé. Không có nhịp đều đặn nào. Khi cơ chất cao, enzyme làm việc thành từng đợt, giữa các đợt là những quãng lặng. Có vẻ nó chập chờn giữa những dạng nhanh hơn và chậm hơn. Vậy mà tốc độ trung bình của một phân tử, lấy trong một thời gian dài, vẫn theo phương trình Michaelis-Menten [@english2006].

Vậy định luật là một phát biểu về trung bình. Nó không cho bạn biết khi nào vòng tiếp theo bắt đầu.
