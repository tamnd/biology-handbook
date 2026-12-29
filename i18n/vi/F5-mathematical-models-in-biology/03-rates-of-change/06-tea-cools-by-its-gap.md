---
title: Trà nguội theo độ lệch của nó
source: content/F5-mathematical-models-in-biology/03-rates-of-change/06-tea-cools-by-its-gap.md
source_hash: "2a83c031"
translator: agent:f5-ch03
reviewed_by: ""
---

Con chim cút vẫn chưa về tổ. Một quả trứng không chứa những thứ ra đi từng cái một, như máu chứa caffeine. Nó chứa hơi ấm. Nhưng bạn hãy vòng tay ôm một ly trà và đợi. Lúc đầu trà nguội nhanh, rồi chậm hơn, cuối cùng nó ấm bằng căn phòng và ở yên đó. Có phải vẫn là phương trình ấy không?

## Cái cạn dần là độ lệch

Trà ấm bằng căn phòng thì không nguội chút nào. Trà ấm hơn căn phòng một ít thì nguội một ít. Điều thúc đẩy sự mất nhiệt là khoảng cách giữa nhiệt độ của trà và nhiệt độ của phòng. Năm 1701, Isaac Newton in một bài báo ngắn về các độ của nhiệt, bằng tiếng Latin và không đề tên, trong đó một vật nóng mất nhiệt tỉ lệ với hiệu này [@newton1701; @winterton1999]. Viết thành một phương trình tốc độ, với $T$ là nhiệt độ của trà và $T_\mathrm{room}$ là nhiệt độ của phòng:

$$ \frac{dT}{dt} = -g\,(T - T_\mathrm{room}). $$ {#eq:f5-03-cooling}

Gọi độ lệch là $u = T - T_\mathrm{room}$. Căn phòng không đổi, nên $u$ thay đổi với cùng tốc độ như $T$, và $du/dt = -g\,u$. Đây là @eq:f5-03-decay với một chữ khác. Nói bằng lời: *trà mất những phần bằng nhau của độ lệch vẫn còn.* Ta không cần toán mới: $u = u_0\,e^{-g t}$.

Điều đó trả lời câu hỏi thứ hai trong phần dự đoán. Trong căn phòng 25 °C, trà 65 °C có độ lệch 40 độ, và trà 45 °C có độ lệch 20 độ. Trong phút tiếp theo, ly nóng hơn mất số độ gấp khoảng hai lần.

::: example ex:f5-03-tea-at-ten (Một ly trà sau mười phút)
Một ly trà có 50 °C trong căn phòng 26 °C, nên độ lệch ban đầu là 24 độ. Giả sử $g$ là 0,030 mỗi phút, một giá trị bịa ra. Sau mười phút, phần còn lại của độ lệch là $e^{-0.030 \times 10} = 0.74$. Đó là $0.74 \times 24 = 17.8$ độ, nên trà có $26 + 17.8 = 43.8$ °C.
:::

Định luật này là một quy tắc gần đúng. Không khí phía trên một ly nóng bốc lên nhanh hơn khi độ lệch lớn, và trà nóng còn mất nhiệt theo hơi nước. Cả hai làm $g$ lớn hơn lúc đầu.

## Ổ trứng vắng mẹ

Trong một buổi tối lạnh, trứng nguội nhanh chừng nào, và nằm sát bên nhau có giúp gì không? Miroslav Šálek và Markéta Zárybnická đã đo điều này trên trứng chim cút Nhật Bản (*Coturnix japonica*) bằng một máy ảnh nhìn thấy hơi ấm.

::: evidence ev:f5-03-quail-eggs (Độ lệch của một quả trứng có khép lại theo những phần bằng nhau không?)
*Câu hỏi.* Vỏ của một quả trứng ấm có nguội đi theo một phần không đổi của độ lệch so với không khí không, và phần ấy có phụ thuộc vào chỗ nằm của quả trứng không?

*Phương pháp.* Trứng tươi nằm trong tủ ấp 38 °C một giờ, rồi được đưa ra không khí 12 °C. Máy ảnh đọc nhiệt độ vỏ tại chín điểm của mỗi quả. Có 17 quả đơn lẻ, mỗi quả chụp ba ảnh. Các nhóm tám quả nằm trong một chỗ trũng, cứ khoảng 79 giây chụp một ảnh trong nửa giờ [@salek2015]. Chúng tôi lấy các giá trị trung bình từ bảng số liệu mở của các tác giả.

*Đối chứng.* Mọi quả trứng đều được làm ấm như nhau, ở trong cùng loại không khí và trước cùng một máy ảnh. Phần trong và phần ngoài của một nhóm được đọc trên cùng một ảnh, nên chúng chỉ khác nhau ở chỗ nằm.

*Kết quả.* Trên trục logarit, độ lệch của một nhóm giảm gần theo một đường thẳng. Trong nhóm ở @fig:f5-03-quail-eggs, mỗi phút phần ngoài mất 4,0 phần trăm độ lệch của nó và phần trong mất 2,7 phần trăm. Với trứng đơn lẻ, một đường thẳng qua ba giá trị trung bình cho 8,9 phần trăm mỗi phút.

*Loại trừ.* Sự nguội với tốc độ không đổi bị loại trừ: một quả trứng đơn lẻ mất 11,2 độ trong 8,8 phút đầu và chỉ 3,2 độ trong 7,9 phút tiếp theo.

*Còn bỏ ngỏ.* Với vỏ trứng, định luật không đúng hoàn toàn. Ở trứng đơn lẻ, phần mất đi là khoảng 10 phần trăm mỗi phút lúc đầu và 7 phần trăm về sau. Các nhóm nằm trong chỗ trũng còn trứng đơn lẻ thì không, nên phép so sánh giữa chúng trộn lẫn tác dụng của những quả bên cạnh với tác dụng của chỗ trũng.
:::

::: figure fig:f5-03-quail-eggs {fig=f5-03-quail-eggs width=1 alt="Hai đồ thị nhiệt độ đo được của vỏ trứng trong không khí 12 độ C. Hình a: nhiệt độ vỏ trứng theo phút. Trong 34 phút, các chấm của phần trong một nhóm tám quả trứng hạ từ 32 xuống 20 độ, và các chấm của phần ngoài từ 33 xuống 18. Ba chấm của những quả trứng đơn lẻ hạ từ 31 xuống 16 trong 17 phút. Các đường đứt nét của mô hình đi qua mỗi bộ chấm. Một đường chấm đánh dấu nhiệt độ không khí. Hình b: độ lệch so với không khí trên trục logarit. Ba bộ chấm nằm gần những đường thẳng, trứng đơn lẻ nằm trên đường dốc nhất."}
Trứng cút ấm trong không khí 12 °C. (a) Nhiệt độ của vỏ. (b) Độ lệch so với không khí trên trục logarit. Các chấm là trung bình qua các điểm của một ảnh, và các đường là định luật phần bằng nhau với một $g$ cho mỗi bộ chấm. Nhóm này là ổ số 1 theo cách xếp có trật tự, với 28 ảnh. Dữ liệu của @salek2015, CC BY, các giá trị trung bình do các tác giả sách này tính.
:::

::: example ex:f5-03-egg-gap (Tính tốc độ của một quả trứng đơn lẻ)
*Lấy các độ lệch.* Vỏ trung bình của 17 quả đơn lẻ có 30,68 °C lúc đầu, 19,47 °C sau 8,84 phút và 16,23 °C sau 16,71 phút. Không khí có 12 °C. Vậy các độ lệch là 18,68; 7,47 và 4,23 độ.

*Lấy phần mất mỗi phút trong khoảng thứ nhất và trong khoảng thứ hai:*
$$ \frac{\ln (18.68 / 7.47)}{8.84} = 0.104, \qquad \frac{\ln (7.47 / 4.23)}{16.71 - 8.84} = 0.072. $$

*Đánh giá.* Nếu định luật đúng hoàn toàn, hai số này phải bằng nhau. Phần mất đi đã giảm gần một phần ba, nên một con số $g$ chỉ tả các quả trứng này một cách gần đúng. Một đường thẳng qua cả ba điểm cho 0,089 mỗi phút, và với nó độ lệch giảm một nửa sau khoảng 7,8 phút. Ở giữa nhóm, nó giảm một nửa sau 26 phút.
:::

Vậy phần giữa của nhóm giữ hơi ấm lâu gấp khoảng ba lần một quả trứng đơn lẻ. Bề mặt của nó hướng ra không khí lạnh ít hơn, và chỗ trũng có lẽ cũng giúp. Trong mô hình, tất cả những điều ấy là một con số, $g$.

## Quan sát tại nhà

::: lab lab:f5-03-tea-cools (Trà nguội khi có nắp và không có nắp) {kind=home kit=kitchen hazard=1 minutes=240 days=1 replicates=5 control="một ly thứ hai cùng loại với cùng thứ nước ấm và một cái nắp đậy hờ, trên cùng một bàn, cùng một lúc" people=none}
*Câu hỏi.* Một ly nước ấm có mất cùng một phần độ lệch của nó trong mỗi khoảng thời gian không, và một cái nắp đậy hờ làm gì với phần ấy?

*Dự đoán của bạn.* Hãy viết ra trước khi bắt đầu. Sau bao nhiêu phút, độ lệch của mỗi ly sẽ còn một nửa so với lúc đầu?

::: safety
Dùng nước ấm và không bao giờ dùng nước sôi, nhiều nhất là 50 °C, như nước từ vòi nước ấm. Nắp phải đậy hờ để hơi ấm thoát ra được. Để các ly ở giữa bàn, xa trẻ nhỏ và xa dây điện. Nếu nhiệt kế thuỷ tinh vỡ, đừng chạm vào các mảnh. Đừng uống nước của thí nghiệm.
:::

*Bạn cần.* Hai cái ly giống nhau, một cái nắp đậy hờ hoặc một cái đĩa nhỏ, một nhiệt kế nhà bếp đọc được ít nhất tới nửa độ, một cái đồng hồ, nước ấm từ cùng một bình, giấy và máy tính bỏ túi.

*Các bước.*

1. Đo nhiệt độ của phòng cạnh hai cái ly, ở chỗ không có nắng, và ghi lại.
2. Rót nước từ cùng một bình vào hai ly tới cùng một độ cao. Đậy một ly bằng cái nắp đậy hờ.
3. Khuấy mỗi ly một lần, đọc nhiệt độ và bấm giờ.
4. Cứ hai phút đọc lại một lần, trong 40 phút. Chỉ nhấc nắp để đọc, lần nào cũng trong cùng một thời gian ngắn.
5. Cuối cùng đo lại nhiệt độ phòng.
6. Làm lại toàn bộ năm lần, và mỗi lần đổi ly được đậy nắp. Năm lần làm hết một buổi sáng và một buổi chiều.

*Bảng của bạn.* Ghi thời gian, hai nhiệt độ, hai độ lệch so với phòng, và logarit của mỗi độ lệch. Bảng ở đây cho mỗi lần đọc thứ năm và có số liệu mô phỏng, do chúng tôi tạo ra bằng phương trình cùng một sai số đọc ngẫu nhiên. Chưa ai làm bài này với bộ dụng cụ của chúng tôi.

| Phút | Ly mở, °C | Có nắp, °C | Độ lệch, ly mở | Độ lệch, có nắp | Độ lệch, ly mở, chia cho số ngay trước |
|---|---|---|---|---|---|
| 0 | 48,0 | 48,0 | 22,0 | 22,0 | |
| 10 | 41,5 | 43,5 | 15,5 | 17,5 | 0,70 |
| 20 | 37,0 | 40,5 | 11,0 | 14,5 | 0,71 |
| 30 | 33,5 | 37,5 | 7,5 | 11,5 | 0,68 |
| 40 | 31,5 | 35,5 | 5,5 | 9,5 | 0,73 |

*Làm việc với các con số.* Phòng ở 26 °C. Cứ mười phút thì còn lại khoảng 70 phần trăm độ lệch, dấu hiệu của những phần bằng nhau. Sau đó hãy vẽ logarit của độ lệch theo thời gian, đặt một cây thước dọc theo các chấm và đọc độ dốc. Với bảng này, ly mở có $g = \ln(22.0/5.5)/40 = 0.035$ mỗi phút và ly có nắp có $\ln(22.0/9.5)/40 = 0.021$. Hãy cho biết trung bình của năm lần làm, cùng giá trị nhỏ nhất và lớn nhất.

*Điều gì có thể sai.* Căn phòng có thể ấm lên. Nhiệt kế cần vài giây để theo kịp. Hơi nước có thể đặt những điểm đầu của ly mở lên một đường dốc hơn, và đó là một phát hiện chứ không phải một lỗi.

*Dọn dẹp.* Đổ nước đã nguội vào bồn hoặc tưới cây, rồi rửa ly.
:::

::: check chk:f5-03-gap-not-temperature
Một chai nước 5 °C lấy từ tủ lạnh đặt trong căn phòng 25 °C. @eq:f5-03-cooling nói gì về nhiệt độ của nó? Độ lệch mang dấu gì, và điều gì xảy ra với độ lệch ấy?
:::
