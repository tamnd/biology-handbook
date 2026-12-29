---
title: Bùn trong lọ, và bùn trong rotor
source: content/F7-laboratory-methods/05-spinning/01-mud-in-a-jar-and-mud-in-a-rotor.md
source_hash: "e242d21c"
translator: agent:f7-ch05
reviewed_by: ""
---

Hãy nhìn lại cái lọ trên bàn. Cát rơi xuống ngay trước mắt bạn. Những hạt mịn nhất thì sáng hôm sau vẫn lơ lửng trong nước. Vậy mà mẩu thạch anh nào cũng có khối lượng riêng như nhau. Vì thế thứ sắp xếp đám bùn không phải là khối lượng riêng. Đó là kích thước.

## Ba lực trên một hạt

Hãy đi theo một hạt trong nước lặng. Có ba lực tác dụng lên nó, như trong @fig:f7-05-settling.

*Trọng lượng* kéo xuống. *Lực đẩy nổi* đẩy lên: nước đỡ hạt bằng một lực đúng bằng trọng lượng của phần nước mà hạt đã chiếm chỗ. Phần trọng lượng còn lại phụ thuộc vào *hiệu* của hai khối lượng riêng. Một hạt có khối lượng riêng bằng nước thì chẳng còn lại gì, và nó lơ lửng yên một chỗ.

Lực thứ ba là *lực cản* của nước. Nó chống lại chuyển động, và nó tăng theo tốc độ. Vì vậy hạt chỉ nhanh dần cho đến khi lực cản bằng phần trọng lượng còn lại. Khi ấy tổng các lực bằng không, và hạt đi tiếp với tốc độ đều. Với một hạt bụi, chuyện này xảy ra trong chưa đến một phần nghìn giây.

::: figure fig:f7-05-settling {fig=f7-05-settling width=1 alt="Phần a: một hạt tròn có một mũi tên dài hướng xuống là trọng lượng, và hai mũi tên ngắn hơn hướng lên là lực đẩy nổi và lực cản. Phần b: một cột nước có ba hạt cùng xuất phát. Hạt nhỏ nhất đã chìm 1 bước, hạt rộng gấp đôi chìm 4 bước, và hạt rộng gấp ba chìm 9 bước."}
(a) Một hạt chìm với tốc độ đều. Hai mũi tên hướng lên cộng lại dài bằng mũi tên hướng xuống. Độ dài các mũi tên là của thạch anh trong nước. (b) Ba hạt thạch anh có chiều rộng 1, 2 và 3, một lúc sau khi cùng xuất phát. Chúng đã chìm 1, 4 và 9 bước.
:::

## Quy tắc viết bằng kí hiệu

Lực cản lớn bao nhiêu? Một quả cầu rộng $d$ chuyển động chậm với tốc độ $v$ qua một chất lỏng thì chịu lực cản $3\pi\eta d v$. Đây là quy tắc Stokes. Chữ $\eta$ là độ nhớt của chất lỏng. Mật ong có độ nhớt lớn. Quy tắc này đúng khi dòng chảy êm. Trong nước, điều đó nghĩa là những hạt mảnh hơn khoảng một phần mười milimet.

::: derivation der:f7-05-settling-speed (Tốc độ của một hạt đang lắng) {lean="none: algebra with the rule of Stokes, a physical law"}
Hạt là một quả cầu rộng $d$ có khối lượng riêng $\rho_\mathrm{p}$, trong một chất lỏng có khối lượng riêng $\rho$. Một quả cầu rộng $d$ có thể tích $\frac{\pi}{6}d^3$. Phần trọng lượng còn lại sau lực đẩy nổi là
$$ F = \frac{\pi}{6}d^3(\rho_\mathrm{p} - \rho)g. $$
Khi tốc độ đã đều, lực cản lớn đúng bằng lực này:
$$ 3\pi\eta d v = \frac{\pi}{6}d^3(\rho_\mathrm{p} - \rho)g. $$
Chia cả hai vế cho $3\pi\eta d$. Trong ba thừa số $d$, một thừa số biến mất:
$$ v = \frac{(\rho_\mathrm{p} - \rho)g\,d^2}{18\eta}. $$ {#eq:f7-05-settling-speed}
:::

Hãy đọc @eq:f7-05-settling-speed bằng lời. Phần trọng lượng còn lại tăng theo lập phương của chiều rộng, còn lực cản chỉ tăng theo chiều rộng. Thương của chúng giữ lại một bình phương. Rộng gấp đôi thì nhanh gấp bốn. Rộng gấp mười thì nhanh gấp một trăm. Hiệu của hai khối lượng riêng chỉ góp mặt một lần: hiệu gấp đôi thì tốc độ gấp đôi.

::: example ex:f7-05-one-grain (Một hạt bùn mịn)
Một hạt thạch anh rộng \qty{10}{\micro m}. Thạch anh có khối lượng riêng \qty{2650}{kg/m^3} [@uliana2025], nên nó nặng hơn nước \qty{1650}{kg/m^3}. Độ nhớt của nước ở 20 °C khoảng \qty{1.0e-3}{Pa s} [@huber2009]. Hạt chìm nhanh đến đâu?
$$ v = \frac{(\qty{10}{\micro m})^2 \times \qty{1650}{kg/m^3} \times \const{g}}{18 \times \qty{1.0e-3}{Pa s}} = \qty{9.0e-5}{m/s}. $$
Đó là \qty{0.09}{mm} trong một giây. Qua mười xentimét nước nó mất $100/0.09 = 1111$ giây, tức khoảng 18,5 phút. Một hạt rộng gấp đôi cần một phần tư thời gian ấy, chưa đến năm phút. Một hạt chỉ rộng bằng một phần mười thì cần lâu gấp một trăm lần, 31 giờ.
:::

::: estimate est:f7-05-jar-times (Hạt nào rơi trong một phút, trong hai giờ, trong hai ngày?)
Một tờ hướng dẫn cho người làm vườn viết: cát xuống hết sau 1 phút, bùn mịn (silt) sau 2 giờ, sét sau 48 giờ [@clemsonjar]. Với \qty{10}{cm} nước, đó là những hạt rộng bao nhiêu? Giải @eq:f7-05-settling-speed để tìm chiều rộng, với tốc độ là độ sâu chia cho thời gian. Với một phút, các con số cho
$$ d = \sqrt{\frac{18 \times \qty{1.0e-3}{Pa s} \times \qty{0.10}{m}}{\qty{1650}{kg/m^3} \times \const{g} \times \qty{60}{s}}} = \qty{43}{\micro m}. $$
Hai giờ dài gấp 120 lần, nên chiều rộng nhỏ đi $\sqrt{120} = 11$ lần, khoảng \qty{4}{\micro m}. Hai ngày cho \qty{0.8}{\micro m}. Sét còn có những hạt mịn hơn nhiều. Chúng ở lại trên cao lâu hơn hẳn.
:::

## Từ cái lọ đến rotor

Tế bào là một cái túi đựng những thứ nhỏ. Một ti thể rộng khoảng một micromet, và chỉ nặng hơn nước quanh nó một chút. Trong lọ nó cần nhiều tháng mới xuống đến đáy, và sẽ thối rữa trên đường. Nhưng có một chữ trong @eq:f7-05-settling-speed nằm trong tay ta: ta có thể đặt một thứ lớn hơn vào chỗ của $g$.

::: definition def:f7-05-centrifugation (Li tâm) {lean="none: the name of a laboratory method"}
**Li tâm** là tách các phần của một hỗn hợp bằng cách quay nhanh nó quanh một trục. Các phần đi qua chất lỏng, rời xa trục, mỗi phần với tốc độ riêng, cho đến khi chúng tới cuối ống hoặc tới chỗ mà khối lượng riêng của chúng bằng của chất lỏng.
:::

Bộ phận giữ các ống và quay là *rotor*. Cục nằm ở cuối ống là *cặn*, và chất lỏng ở trên nó là *dịch nổi*. Sách này gọi nó là phần dịch trong, dù nó đầy những phân tử mà bạn không nhìn thấy.

Một lần quay đo cái gì? Nó đo một thứ đi qua chất lỏng này nhanh đến đâu. Muốn đi từ đó đến câu "đây là ti thể", bạn phải giả định rằng không có gì khác đi nhanh bằng. Nhưng một vật lớn có khối lượng riêng thấp và một vật nhỏ có khối lượng riêng cao có thể đi cùng tốc độ. Vậy cái nhãn trên ống chỉ là một lời đoán cho đến khi có người kiểm tra bên trong. @sec:pellets-in-four-spins và @sec:was-the-fraction-pure làm việc ấy.

::: lab lab:f7-05-mud-in-five-jars (Cát, bùn mịn và sét trong năm cái lọ) {kind=home kit=kitchen adult=true hazard=1 minutes=150 days=1 replicates=5 control="một lọ thứ sáu có nước và không có đất" people=none organisms=""}
*Câu hỏi.* Năm lần múc cùng một loại đất cho phần cát khớp nhau đến đâu?

*Bạn cần* sáu lọ cao bằng nhau, bằng nhựa trong, có nắp, đất vườn không lẫn sỏi, nước, thước kẻ, bút, thìa và đồng hồ.

*Dự đoán trước.* Khi nào bạn đọc được chữ in qua lớp nước: sau 1 phút, 10 phút hay 2 giờ?

1. Trộn đất cho đều. Cho cùng một số thìa gạt bằng vào năm lọ. Lọ thứ sáu là đối chứng và không có đất.
2. Đổ nước vào mọi lọ đến cùng một độ cao. Đậy nắp.
3. Lắc một lọ cho đến khi không còn cục nào. Đặt nó xuống và bấm đồng hồ.
4. Đánh dấu mặt trên của lớp lắng sau 1 phút, rồi một lần nữa sau 2 giờ. Làm như thế với từng lọ.
5. Đặt một dòng chữ in phía sau mỗi lọ, cả lọ đối chứng, và ghi lại bạn có đọc được không.

| Lọ | Lớp lắng sau 1 phút (mm) | Lớp lắng sau 2 giờ (mm) | Cát, tính theo phần của lớp thứ hai | Đọc được chữ không? |
| --- | --- | --- | --- | --- |
| 1 | | | | |

*Điều cần báo cáo.* Phần cát trung bình và khoảng của năm lọ. Hãy nói vì sao phần tính theo cái đã lắng sau 2 giờ thì quá cao so với cả mẫu đất. Năm lần múc từ một cái xô cho biết bạn múc khéo đến đâu, chứ không cho biết khu vườn khác nhau từ chỗ này sang chỗ kia ra sao.

::: safety
Hãy làm cùng một người lớn. Đeo găng nếu tay bạn có vết xước, và rửa tay bằng xà phòng khi xong. Đổ các lọ ngoài trời ngay trong ngày, và đừng giữ chúng lại: ở đây không nuôi thứ gì cả. Đừng lắc lọ thuỷ tinh.
:::
:::

::: check chk:f7-05-same-speed
Hai quả cầu chìm trong cùng một thứ nước. Quả A rộng gấp đôi quả B, và khối lượng riêng của nó cao hơn của nước \qty{100}{kg/m^3}. Khối lượng riêng của quả B phải cao hơn nước bao nhiêu để nó chìm nhanh bằng A?
:::
