---
title: Lời giải
source: content/F5-mathematical-models-in-biology/11-the-spike/solutions.md
source_hash: "54c11e74"
translator: agent:f5-ch11
reviewed_by: ""
---

## Bạn đã sẵn sàng chưa?

::: answer chk:f5-11-ready
1. Các ion thuộc một hoặc vài loại. Chúng đi xuôi theo gradien điện hoá: chênh lệch nồng độ và điện thế cùng nhau quyết định chiều đi.
2. Potassium đậm đặc hơn ở bên trong, sodium ở bên ngoài.
3. $dx/dt = k - g x$. Lúc nghỉ $x = k/g$.
4. Sau 2 ms còn phần $e^{-1} = 0.37$, và sau 4 ms còn $e^{-2} = 0.14$.
5. $5/10 = 0.5$ ampe.
:::

## Tự kiểm tra

::: answer chk:f5-11-overshoot
Đỉnh nằm ở $-48 + 90 = 42$ mV. Sau khi bị đánh thủng, điện thế có thể đi đến số không và không xa hơn, nên xung cao nhiều nhất 48 mV.
:::

::: answer chk:f5-11-pull-by-hand
Với 1, 1 và 0: $(115 - 12)/2 = 51.5$ mV, điểm giữa. Với 0, 12 và 0,3: $(-144 + 3.2)/12.3 = -11.4$ mV, gần điểm của potassium.
:::

::: answer chk:f5-11-why-clamp
Điện thế và các độ dẫn. Kẹp điện thế giữ yên điện thế, và nó cũng lấy đi dòng nạp điện cho lớp màng.
:::

::: answer chk:f5-11-turning-point
Lực đẩy là $130 - 115 = +15$ mV, nên điện tích dương bị đẩy ra ngoài. Độ dẫn vẫn dương như trước. Chỉ lực đẩy đã đổi dấu.
:::

::: answer chk:f5-11-four-bolts
$0.5^4 = 0.0625$, một cửa trong mười sáu cửa.
:::

::: answer chk:f5-11-window
Gần như không có: chỉ 3 % cổng chậm đang mở, còn lúc nghỉ là 60 %.
:::

::: answer chk:f5-11-frozen-gates
Trong mô hình, nó ở lại gần 79 mV. Các cửa potassium mở, nhưng sodium không bị chặn, và hai lực kéo gặp nhau ở một điện thế cao.
:::

::: answer chk:f5-11-no-return
Từ giữa, một xung chạy về mỗi đầu. Hai xung gặp nhau thì chặn nhau, vì mỗi xung gặp một đoạn vừa phát xung và chưa thể phát lại.
:::

::: answer chk:f5-11-two-models
Chẳng hạn số tiểu đơn vị trong protein, dòng của cổng, hoặc các bản ghi của từng kênh đơn lẻ.
:::

::: answer chk:f5-11-cost
Dây không có sự chồng nhau. Khi sodium và potassium chạy cùng một lúc, điện tích của chúng triệt tiêu nhau. Cái bơm phải đưa tất cả những ion này trở lại.
:::

::: answer chk:f5-11-which-wrong
Tế bào không đầy sodium: một xung chỉ thay đổi lượng chứa một phần rất nhỏ. Và thời gian chờ đến từ các cổng $h$ và $n$, không phải từ cái bơm.
:::

::: answer chk:f5-11-recall
1. Lớp màng lipid.
2. Dòng của một ion qua mỗi đơn vị diện tích, chia cho lực đẩy.
3. Vì khi đó các thay đổi của dòng cho thấy các thay đổi của độ dẫn.
4. Phần các cổng thuộc một loại đang mở.
5. $n_\infty = \alpha/(\alpha + \beta)$ và $\tau = 1/(\alpha + \beta)$.
6. Vì cả bốn cổng phải mở, và cổng cuối cùng cần thời gian.
7. Cổng $h$ chặn sodium lại, và các cửa $n$ cho potassium đi ra.
8. Đó là một cuộc đua. Nếu sodium không thắng sớm, $n$ và $h$ thắng.
9. Theo căn bậc hai của độ dày.
10. Rằng đường cong có dạng đúng. Bộ máy phía sau nó cần bằng chứng khác.
:::

## Bài tập

::: answer exr:f5-11-m-gate
1. Mức 0,916, hằng số thời gian 0,337 ms. 2. Khoảng sáu lần.
:::
::: solution exr:f5-11-m-gate
Tổng các tốc độ là 2,969 trên mili giây. Vậy mức là $2.72/2.969 = 0.916$, hằng số thời gian là $1/2.969 = 0.337$ ms, và $2.1/0.337 = 6.2$.
:::

::: answer exr:f5-11-dip
$-11.2$ mV, giống như trong bảng.
:::
::: solution exr:f5-11-dip
Tổng các độ dẫn là 8,4. Ba lực kéo cho $(0 - 8.1 \times 12 + 0.3 \times 10.6)/8.4 = (-97.2 + 3.2)/8.4 = -11.2$ mV. Hằng số thời gian chỉ là $1/8.4 = 0.12$ ms, nên điện thế có đủ thời gian để đến mức này.
:::

::: answer exr:f5-11-one-centimetre
Khoảng 2,3 picômol, tức là khoảng $1.4 \times 10^{12}$ ion.
:::
::: solution exr:f5-11-one-centimetre
Diện tích là $\pi \times 0.05 \times 1 = 0.157$ cm². Nhân với 14,5 picômol được 2,3 picômol. Nhân với hằng số Avogadro, $\const{N_A}$, được $1.4 \times 10^{12}$ ion. Sợi trục chứa chừng 690 nanômol potassium, nhiều gấp khoảng 300 000 lần.
:::

::: answer exr:f5-11-poisoned
Không có xung. Điện thế trở lại, nhanh hơn so với một màng cố định. Potassium và dòng rò vẫn chạy.
:::
::: solution exr:f5-11-poisoned
Không có dòng sodium thì không có sự bùng lên. Ở 30 mV trên mức nghỉ, các cổng $n$ bắt đầu mở, nên độ dẫn potassium tăng và lực kéo mạnh lên. Trong mô hình, điện thế ở 9 mV sau 1 ms, còn một màng có độ dẫn cố định thì ở 15 mV.
:::

::: answer exr:f5-11-read-axon-17
1. $\alpha_n$: 0,192 và 0,915. $\beta_n$: 0,072 và 0,037, tất cả trên mili giây. 2. 0,200, 0,990 và 0,090, 0,032. 3. Tốc độ mở khớp tốt hơn.
:::
::: solution exr:f5-11-read-axon-17
Theo @eq:f5-11-level, $\alpha = n_\infty/\tau$ và $\beta = (1 - n_\infty)/\tau$. Với hàng thứ nhất, $0.728/3.8 = 0.192$ và $0.272/3.8 = 0.072$. Các công thức khớp trong vòng 8 % với $\alpha_n$ và trong vòng khoảng 21 % với $\beta_n$. Ở điện thế cao, gần như mọi cổng đều mở, và $\beta_n$ đến từ phần nhỏ còn lại $1 - n$. Ở 109 mV, phần còn lại này là 0,039. Một sai số 0,01 ở $n$ làm $\beta_n$ thay đổi một phần tư.
:::

::: answer exr:f5-11-sodium-rise
1. Có, trong khoảng từ 0,5 đến 1. 2. Nó giảm còn 0,77. 3. Các cổng $h$ và $n$.
:::
::: solution exr:f5-11-sodium-rise
Điểm ở 0,3 nằm dưới đường thẳng, còn các điểm khác nằm gần nó. Ở 40 mV, lực đẩy giảm từ 75 xuống 58 mV, còn 0,77 phần. Dây thần kinh tăng với 0,53 tốc độ của nó. Khi đoạn tăng chậm hơn, $h$ đóng thêm và $n$ mở thêm trước đoạn dốc, nên $g_\mathrm{Na}$ cũng nhỏ hơn. Trong mô hình, tất cả những điều này gộp lại cho 0,69 với một nửa lượng sodium. Dây thần kinh mất nhiều hơn mô hình. Hãy ghi một khác biệt như thế ra, và đừng giấu nó.
:::

::: answer exr:f5-11-units-of-speed
Phần còn lại dưới dấu căn là $\mathrm{m^2/s^2}$.
:::
::: solution exr:f5-11-units-of-speed
$Ka$ có đơn vị m/s. $\rho C$ có đơn vị ôm nhân fara, chia cho mét. Một ôm nhân một fara là một culông trên mỗi ampe, tức là một giây. Vậy thương có đơn vị $\mathrm{m^2/s^2}$, và căn của nó là mét trên giây. Với điện trở suất lớn hơn, dòng đến vòng kế tiếp nhỏ hơn, nên cần nhiều thời gian hơn để đẩy vòng ấy qua ngưỡng.
:::

::: answer exr:f5-11-foot
1. $n \approx \alpha t$. 2. Theo $\alpha^4 t^4$. 3. Không. Một cổng cho đoạn đầu thẳng, không có chân bằng phẳng.
:::
::: solution exr:f5-11-foot
Với $n_0 = 0$, đường cong là $n = n_\infty(1 - e^{-t/\tau})$. Với thời gian ngắn, $e^{-t/\tau}$ gần bằng $1 - t/\tau$, nên $n \approx n_\infty t/\tau = \alpha t$, vì $n_\infty/\tau = \alpha$. Cửa mở với xác suất $n^4 \approx \alpha^4 t^4$. Một cổng đơn bắt đầu ngay với độ dốc $\alpha$, dù $\alpha$ nhỏ đến đâu.
:::

::: answer exr:f5-11-escape
1. 10 ms. 2. Bán kính khoảng 1,1 mm. 3. Mỗi sợi trong số đó vẫn chậm như một sợi trục mảnh.
:::
::: solution exr:f5-11-escape
Thời gian là $0.20/20 = 0.010$ s. Để mất 5 ms, tốc độ phải là 40 mét trên giây. Bán kính tăng theo bình phương của tốc độ: $238 \times (40/18.8)^2 = 1080$ µm, một sợi trục dày hơn 2 mm. Trong mười sợi trục mảnh, không sợi nào đưa thông điệp của mình đi nhanh hơn. Tốc độ đến từ con đường rộng ở bên trong *một* sợi trục.
:::

::: answer exr:f5-11-let-go
Ở dưới mức nghỉ, $h$ mở và $n$ đóng, và cả hai thay đổi chậm sau khi buông.
:::
::: solution exr:f5-11-let-go
Ở 3,3 mV dưới mức nghỉ, mức của $h$ là 0,70 chứ không phải 0,60, và mức của $n$ là 0,27 chứ không phải 0,32. Luỹ thừa bốn làm độ dẫn potassium giảm còn một nửa. Khi dòng ngừng, điện thế trở lại trong một hai mili giây, và $m$ đi theo nó. Nhưng $h$ và $n$ vẫn còn giá trị từ trước đó, nên sodium thắng cuộc đua mà không cần cú đẩy nào. Dây thần kinh trong các thí nghiệm cũng phát xung sau khi được buông như thế [@hodgkin1952].
:::

::: answer exr:f5-11-who-carries
Đổi lượng potassium bên ngoài, và nhìn điểm đổi chiều của dòng lúc muộn.
:::
::: solution exr:f5-11-who-carries
Mở các lối muộn bằng một bước nhảy lên. Rồi nhảy đến các điện thế khác nhau và tìm điện thế mà ở đó dòng lúc muộn biến mất. Lặp lại việc này với nhiều potassium hơn trong nước. Nếu potassium mang dòng, điểm đổi chiều phải dời đi đúng lượng mà phương trình Nernst cho. Nếu nó không dời, ý tưởng sai. Nếu nó dời ít hơn, một ion thứ hai có tham gia.
:::

::: answer exr:f5-11-brain-in-a-box
Một đường khớp với nhiều con số tự do nói được ít về cơ chế.
:::
::: solution exr:f5-11-brain-in-a-box
Với 200 con số tự do, nhiều bộ máy khác nhau có thể trùng với cùng những bản ghi. Năm 1952, các hằng số đến từ các bản ghi dưới kẹp điện thế, rồi các phương trình dự đoán những thứ chưa được dùng đến: dạng của xung, ngưỡng, thời gian chờ và tốc độ. Dù vậy, các tác giả không nói rằng mình đã biết cơ chế. Hãy hỏi về tế bào não: mô hình đã dự đoán được điều gì mà không được đưa vào từ đầu?
:::

::: hint exr:f5-11-dice
Một cổng đang đóng mở ra với xác suất 1/6 trong mỗi lượt, và một cổng đang mở đóng lại với xác suất 1/12. Hãy coi hai xác suất ấy như hai tốc độ của @eq:f5-11-level.
:::
::: answer exr:f5-11-dice
Về lâu dài, mỗi cổng mở với xác suất 2/3, và cửa mở với xác suất $(2/3)^4 = 0.20$. Một đường ghi thì nhảy, còn tổng của mười đường tăng chậm và nhiễu nhiều.
:::

::: hint exr:f5-11-weaken
Đi từng bước nhỏ giữa 50 và 45 mS/cm². Ở phần thứ hai, hãy đếm số lần điện thế vượt lên qua 50 mV.
:::
::: answer exr:f5-11-weaken
1. Lúc đầu đỉnh giảm chậm: 103 mV ở 100, 99 ở 80, 90 ở 60, 80 ở 50. Giữa 48 và 46 thì xung thất bại. 2. Một xung ở 5 µA/cm², bốn xung ở 7 và sáu xung ở 20. 3. Chiều cao thay đổi dần dần. Còn có xung hay không thì gần như là chuyện có hoặc không.
:::

::: hint exr:f5-11-own-words
Những điều đáng chọn là sự chậm trễ của việc chặn kênh sodium, cái gờ ở đoạn đi xuống, hoặc hai chuyển động trong mỗi tiểu đơn vị của kênh potassium. Hãy bắt đầu từ phép đo.
:::
::: answer exr:f5-11-own-words
Một ví dụ. *Đã thấy:* việc chặn kênh sodium bắt đầu chậm một lúc. *Nguyên nhân:* trong mô hình, $h$ bắt đầu ngay. *Tốt hơn:* một chuỗi trạng thái, trong đó việc chặn đến sau việc mở. *Kiểm tra:* khoảng chậm phải ngắn hơn khi kênh mở nhanh hơn. *Dừng lại:* khi thêm một trạng thái nữa không còn cải thiện dự đoán về dữ liệu mới.
:::
