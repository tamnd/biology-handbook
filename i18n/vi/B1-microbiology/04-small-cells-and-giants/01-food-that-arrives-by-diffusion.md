---
title: Thức ăn đến nhờ khuếch tán
source: content/B1-microbiology/04-small-cells-and-giants/01-food-that-arrives-by-diffusion.md
source_hash: "9c74714a"
translator: agent:b1-ch04
reviewed_by: ""
---

Hãy lấy một viên đường trong hộp, cỡ viên bỏ vào một tách cà phê. Hoà tan nó trong bốn bể bơi Olympic. Khuấy kĩ, rồi nếm. Bạn không nhận ra gì cả.

Glucose ở giữa Đại Tây Dương loãng cỡ đó. Trong nước mặt ở phần giữa đại dương, glucose nằm giữa 0,5 và 2,7 nanomol trong một lít [@munozmarin2013]. Ta lấy 2 nanomol, tức là $c = \qty{2e-6}{mol/m^3}$. Trong một khối lập phương cạnh \qty{1}{\micro m} có khoảng một phân tử glucose. Một vi khuẩn ngoài khơi có thể tích bằng một phần ba mươi khối ấy, và nó sống. Trong thứ canh loãng như vậy, thức ăn đến tế bào bằng cách nào?

## Qua hết lớp vỏ này đến lớp vỏ khác

Bằng [[diffusion|khuếch tán]]. Một phân tử đường trong nước bị va đập từ mọi phía, và nó đi lang thang. [[diffusion-coefficient|Hệ số khuếch tán]] cho biết nó lan ra nhanh thế nào: với glucose trong nước ở 25 °C, hệ số ấy là \qty{6.7e-10}{m^2/s} [@koch1996; @bionumbers109504].

Tập C1 đã dùng điều này để nuôi một tế bào tròn. Quyển ấy cho lượng thức ăn đến là $4\pi DRc$, với một tế bào có bán kính $R$. Ở đó có một bước bạn phải tin: thức ăn loãng dần về phía mặt tế bào dốc đến mức nào. @fig:b1-04-shells cho thấy đường đi đến kết quả trong bốn bước.

::: mechanism mech:b1-04-shells (Thức ăn chảy đến một tế bào tròn thế nào)
1. *Một chỗ hút.* Tế bào lấy vào mọi phân tử chạm vào bề mặt của nó. Vậy ở bề mặt, nồng độ gần bằng không, còn ở xa thì bằng $c$.
2. *Một dòng chảy.* Số phân tử lang thang từ phía đầy sang phía vơi nhiều hơn số quay lại. Cộng mọi bước lang thang ấy lại, ta được một dòng chảy về phía tế bào.
3. *Các lớp vỏ.* Hãy vẽ trong nước một lớp vỏ quanh tế bào, như một lớp vỏ hành, và một lớp thứ hai ở xa hơn. Sau một lúc, bức tranh ổn định, và không có gì dồn lại giữa hai lớp. Vậy mỗi giây có cùng một số phân tử đi qua mỗi lớp vỏ.
4. *Một đường cong.* Lớp vỏ ở ngoài có diện tích lớn hơn, nên cùng dòng chảy ấy trải mỏng hơn, và ở đó nồng độ tăng thoai thoải. Gần tế bào các lớp vỏ nhỏ, và nồng độ tăng dốc.

::: figure fig:b1-04-shells {fig=b1-04-shells width=1 alt="Bốn ô hình. Ô a: một tế bào tròn giữa các chấm, gần nó có ít chấm. Ô b: cũng tế bào ấy, với đường đi gãy khúc của ba phân tử và những mũi tên đậm chỉ vào trong từ bốn phía. Ô c: hai đường tròn đứt nét quanh tế bào, cả hai đều được bốn mũi tên ấy đi qua. Ô d: một đường cong của nồng độ theo khoảng cách từ tâm, tính bằng bán kính tế bào, từ 1 đến 10. Nó bắt đầu ở số không, đạt một nửa ở 2 và chín phần mười ở 10."}
Thức ăn quanh một tế bào tròn lấy vào mọi thứ đến được nó. (a) đến (c) Các chấm là phân tử đường, và số chấm là tự đặt ra. (d) Nồng độ trong nước, do tính toán. Ở chỗ cách bề mặt một bán kính, nồng độ bằng một nửa giá trị ở xa.
:::
:::

Phần còn lại của chương dựa vào kết quả này. Nói bằng lời: tế bào tròn càng lớn thì mỗi mẩu của nó được càng ít thức ăn. Lượng ấy giảm theo bình phương của bán kính.

::: proposition prop:b1-04-supply-falls (Lượng thức ăn cho mỗi đơn vị thể tích)
Một tế bào tròn bán kính $R$ nằm trong nước yên. Thức ăn trong nước có hệ số khuếch tán $D$, và nồng độ của nó ở xa không đổi, bằng $c$. Bức tranh đã ổn định. Khi đó lượng thức ăn lớn nhất có thể đến tế bào trong mỗi giây, cho mỗi đơn vị thể tích của nó, là
$$ \frac{3Dc}{R^2}. $$ {#eq:b1-04-supply}
Tế bào được lượng này khi bề mặt của nó lấy vào mọi thứ đến nơi. Một tế bào có bán kính gấp đôi được một phần tư.
:::

::: proof
Gọi $J$ là lượng chảy vào trong qua một lớp vỏ bán kính $r$ trong mỗi giây, với $r \ge R$. Lớp vỏ có diện tích $4\pi r^2$. Dòng chảy qua mỗi đơn vị diện tích bằng $D$ nhân với độ dốc của nồng độ. Vậy
$$ J = 4\pi r^2 D\,\frac{dc(r)}{dr}, \qquad\text{hence}\qquad \frac{dc(r)}{dr} = \frac{J}{4\pi D r^2}. $$
Không có gì dồn lại giữa các lớp vỏ, nên $J$ là cùng một số với mọi $r$. Hàm số có độ dốc này và tiến đến $c$ ở xa là
$$ c(r) = c - \frac{J}{4\pi D r}. $$
Bạn có thể kiểm tra: độ dốc của $-1/r$ là $1/r^2$.

Nồng độ không thể nhỏ hơn không. Ở bề mặt, điều đó nghĩa là $c - J/(4\pi DR) \ge 0$, nên $J \le 4\pi DRc$. Hai vế bằng nhau khi nồng độ ở bề mặt bằng không, tức là khi bề mặt lấy vào mọi thứ đến nơi.

Thể tích của tế bào là $\frac{4}{3}\pi R^3$. Hãy chia dòng chảy lớn nhất cho nó:
$$ \frac{4\pi DRc}{\frac{4}{3}\pi R^3} = \frac{3Dc}{R^2}. $$
Đặt $2R$ vào chỗ của $R$. Dòng dưới thành $4R^2$, và kết quả là một phần tư.
:::

Bản Lean của mệnh đề này còn phải viết. Nó sẽ kiểm tra phần toán của mô hình, chứ không kiểm tra xem một tế bào thật trong biển có giống mô hình không.

Chứng minh này cũng cho đường cong của @fig:b1-04-shells. Với $J = 4\pi DRc$, nồng độ là $c(r) = c\,(1 - R/r)$. Ở $r = 2R$ nó bằng một nửa của $c$, và ở $r = 10R$ nó bằng chín phần mười.

## Một tế bào nhỏ và hai tế bào lớn hơn

Bây giờ hãy đặt số thật vào. *Pelagibacter*, một vi khuẩn thường gặp ngoài khơi, có khối lượng khô khoảng 12 femtogam, tức là \qty{1.19e-14}{g} [@cermak2017]. Theo một quy tắc áng chừng, một nửa khối lượng khô của tế bào là carbon. Chừng ấy carbon nằm trong 50 triệu phân tử glucose, và ta hỏi tế bào cần bao lâu để bắt được chúng. Tế bào trong mô hình thì tròn và chỉ ăn glucose.

::: example ex:b1-04-sea-cell (Bữa ăn một ngày ngoài khơi)
Lấy một tế bào tròn với $R = \qty{2.0e-7}{m}$, cỡ của *Pelagibacter*. Với glucose, $D = \qty{6.7e-10}{m^2/s}$ và $c = \qty{2e-6}{mol/m^3}$. Lượng thức ăn lớn nhất cho mỗi mét khối tế bào là
$$ \frac{3Dc}{R^2} = \qty{0.10}{mol/(m^3 s)}. $$
Với cả tế bào, nó là $J = 4\pi DRc = \qty{3.4e-21}{mol/s}$. Một mol là $\const{N_A}$ phân tử, nên mỗi giây có khoảng 2 030 phân tử glucose đến được tế bào. Để có 50 triệu, tế bào cần 24 600 giây, chưa đến 7 giờ.
:::

Canh loãng, nhưng vẫn đủ. Bây giờ hãy cho tế bào lớn hơn và không đổi gì khác. Một tế bào có bán kính gấp mười cần lượng đường gấp một nghìn và chỉ được gấp mười.

| Bán kính | Số phân tử mỗi giây | Lượng cho mỗi thể tích, mol/(m³ s) | Thời gian để bắt đủ carbon của chính nó |
| --- | --- | --- | --- |
| \qty{0.2}{\micro m} | 2 030 | 0,10 | 7 giờ |
| \qty{2}{\micro m} | 20 300 | 0,0010 | 28 ngày |
| \qty{20}{\micro m} | 203 000 | 0,000010 | 7,8 năm |

Tế bào lớn nhất trong ba tế bào bắt được nhiều nhất và chết đói trước tiên. Đây là các giới hạn trên, vì mô hình cho tế bào mọi phân tử đến nơi. *Pelagibacter* thật sống bằng nhiều loại phân tử nhỏ, chứ không riêng glucose. Trong một phòng thí nghiệm, số tế bào của nó tăng gấp đôi sau khoảng 35 giờ [@zhao2017].

## Làm sao ta biết trong biển có gì?

Cái bảng dựa vào một con số, 2 nanomol. Không cái cân nào cân được ít đường đến thế trong nước mặn. Vậy người ta đo nó thế nào?

::: evidence ev:b1-04-sugar-in-the-sea (Trong nước biển có bao nhiêu glucose?)
*Câu hỏi.* Trong nước mặt Đại Tây Dương có bao nhiêu glucose tự do?

*Phương pháp.* María del Carmen Muñoz-Marín và các cộng sự để cho vi khuẩn trong nước làm việc đo. Ở 38 nơi, họ đổ đầy những ống nhỏ bằng \qty{1.6}{mL} nước biển tươi. Họ thêm glucose có hydro phóng xạ, với vài lượng rất nhỏ từ 0,25 đến 1,25 nanomol trong một lít. Ở bốn thời điểm trong vòng 90 phút, họ dừng một ống lại và đếm xem có bao nhiêu chất đánh dấu trong tế bào [@munozmarin2013].

*Ý tưởng.* Tế bào không phân biệt được đường đánh dấu với đường có sẵn từ trước. Khi đã có nhiều đường, thêm một ít chẳng thay đổi bao nhiêu. Khi gần như không có đường, mỗi lần thêm làm cho cả lượng đường được dùng hết chậm hơn. Vì thế người ta vẽ thời gian dùng hết lượng đường theo lượng đã thêm. Đường thẳng qua các điểm được kéo dài về bên trái. Chỗ nó gặp trục cho biết lượng đường có sẵn lúc đầu.

*Đối chứng.* Mỗi mẫu nước được so với chính nó, ở vài thời điểm và vài lượng thêm vào. Nếu tế bào không lấy đường đều đặn, các điểm sẽ rời khỏi đường thẳng. Phần bài báo mà chúng tôi đọc không nêu ống nào có tế bào chết, và đó là một chỗ trống đáng hỏi.

*Kết quả.* Từ 0,5 đến 2,7 nanomol trong một lít [@munozmarin2013].

*Loại trừ.* Một vùng biển có hàng micromol glucose tự do. Khi ấy thêm một nanomol sẽ không thay đổi gì.

*Còn bỏ ngỏ.* Đây là trung bình trên một mililít. Gần một tế bào tảo đang chết, lượng đường có thể cao hơn nhiều trong vài phút. Một tế bào tìm được bao nhiêu thức ăn ở những chỗ như vậy thì chưa rõ.
:::

## Một tấm lưới ít nút

Đường không tự đi qua màng. Nó được các [[receptor|thụ thể]] và protein mang bắt lấy, và tế bào cần chúng cho cả trăm thứ khác nhau. Có phải phủ thụ thể bắt đường lên toàn bộ bề mặt không?

Hãy nghĩ đến một con ruồi trong căn phòng có một cửa sổ mở. Nó đâm vào tường hết lần này đến lần khác, và cuối cùng nó ra được. Một phân tử đường ở gần tế bào cũng vậy. Khi chạm vào bề mặt mà trượt thụ thể, nó không bỏ đi ngay. Nó còn chạm vào bề mặt gần chỗ ấy nhiều lần nữa.

Howard Berg và Edward Purcell đã tính xem điều đó nghĩa là gì [@berg1977]. Một tế bào tròn có bán kính $a$ và $N$ thụ thể. Mỗi thụ thể là một mảng tròn nhỏ bán kính $s$. Phần mà tế bào được, so với mẻ lớn nhất, là
$$ \frac{Ns}{Ns + \pi a}. $$ {#eq:b1-04-receptors}

::: example ex:b1-04-half-the-catch (Một nửa mẻ lưới)
Một tế bào có bán kính $a = \qty{1000}{nm}$ và các thụ thể với $s = \qty{1}{nm}$. Nó được một nửa mẻ lớn nhất khi $Ns = \pi a$, tức là khi
$$ N = \frac{\pi a}{s} = \qty{3142}{}. $$
Các mảng này phủ $N\pi s^2$ trong bề mặt $4\pi a^2$. Phần được phủ là $3142/(4 \times 10^{6}) = 0.00079$, chưa đến một phần mười của một phần trăm.
:::

Với 10 000 thụ thể tế bào được 76 phần trăm, và với 30 000 nó được 91 phần trăm. Bề mặt trông vẫn gần như trống, còn chỗ cho thụ thể của cả trăm loại thức ăn khác. Đây là đáp án cho tiên đoán thứ hai của bạn: một nửa.

Bơi có giúp gì không? Với một tế bào cỡ \qty{1}{\micro m} bơi \qty{30}{\micro m} mỗi giây, phép tính của Berg và Purcell cho thấy gần như không được thêm gì, với những phân tử nhỏ như đường. Khuếch tán làm vơi vùng nước gần tế bào nhanh hơn tế bào rời khỏi vùng ấy. Bơi có ích khi nó dẫn đến một nơi có nhiều thức ăn hơn [@berg1977].

## Khuếch tán trên bàn bếp

::: lab lab:b1-04-dice-in-the-sea (Một phân tử đường làm bằng xúc xắc) {kind=home kit=kitchen hazard=0 minutes=60 days=1 replicates=20 people=none control="cùng hai mươi chuyến đi ấy được đọc cho một tế bào nhỏ và một tế bào lớn, nên bán kính của tế bào là khác biệt duy nhất"}
*Câu hỏi.* Một phân tử xuất phát ở gần một tế bào. Nó chạm vào tế bào bao nhiêu lần trong một trăm chuyến, và điều gì thay đổi khi tế bào có bán kính gấp đôi?

*Tiên đoán của bạn.* Phân tử xuất phát cách tâm 3 bước. Tế bào nhỏ có bán kính 1 và tế bào lớn có bán kính 2. Trong 20 phân tử, bao nhiêu phân tử sẽ chạm vào mỗi tế bào?

::: safety
Nguy hiểm duy nhất là một viên xúc xắc trên sàn, nơi trẻ nhỏ hoặc thú nuôi có thể nuốt phải. Hãy nhặt nó lên khi xong. Giấy thì bỏ vào thùng giấy.
:::

*Bạn cần.* Bộ đồ số 0, nhà bếp: một viên xúc xắc, giấy và một cây bút.

*Các bước.*

1. Ba số $x$, $y$ và $z$ là chỗ của phân tử. Tế bào nằm ở 0, 0, 0. Phân tử xuất phát ở 3, 0, 0.
2. Gieo xúc xắc. Được 1 thì cộng một vào $x$, được 2 thì trừ một khỏi $x$. Được 3 thì cộng một vào $y$, được 4 thì trừ một khỏi $y$. Được 5 thì cộng một vào $z$, được 6 thì trừ một khỏi $z$. Ghi lại chỗ mới.
3. Sau mỗi bước, hãy tính $x^2 + y^2 + z^2$. Đó là bình phương của khoảng cách đến tâm.
4. Khi tổng bằng 4 hoặc nhỏ hơn lần đầu tiên, hãy viết "chạm tế bào lớn". Rồi đi tiếp.
5. Khi tổng bằng 1 hoặc nhỏ hơn, hãy viết "chạm tế bào nhỏ" và dừng lại. Khi tổng bằng 36 hoặc lớn hơn, phân tử đã lạc trong biển, và bạn dừng lại.
6. Làm 20 chuyến, mỗi chuyến khoảng 23 lần gieo.
7. *Đối chứng.* Hãy đếm cả hai loại chạm trên cùng 20 chuyến ấy. Khi đó chỉ có bán kính là khác. Để kiểm tra viên xúc xắc, hãy đếm 120 lần gieo đầu tiên: mỗi mặt phải ra khoảng 20 lần.

*Từ số đếm đến câu trả lời.* Hãy chia số lần chạm cho 20, với mỗi tế bào. Một máy tính đã chơi 100 000 chuyến theo luật này. Tế bào lớn được chạm trong 46 trên 100 chuyến, và tế bào nhỏ trong 20 trên 100. Vậy với 20 chuyến bạn chờ khoảng 9 lần và 4 lần, và lệch hai hay ba so với các số này chỉ là ngẫu nhiên. Bán kính gấp đôi cho khoảng gấp đôi thức ăn. Nhưng tế bào lớn có thể tích gấp tám.

*Điều gì có thể sai.* Một phân tử thật đi những bước dài ngắn đủ cỡ theo mọi hướng, và nó có thể quay lại từ chỗ xa hơn 6 bước. Lí thuyết cho các quả cầu nhẵn cho 50 và 20 trên 100.
:::

::: check chk:b1-04-same-flow
Hai lớp vỏ nằm quanh một tế bào, một lớp có bán kính gấp đôi lớp kia. Mỗi giây lớp nào có nhiều phân tử đi qua hơn? Ở lớp nào nồng độ thay đổi dốc hơn?
:::

::: check chk:b1-04-richer-water
Một cái ao có lượng glucose gấp 500 lần ngoài khơi. Thời gian để một tế bào \qty{20}{\micro m} bắt đủ carbon của chính nó thay đổi thế nào? Đó có phải là chỗ tốt cho một tế bào lớn không?
:::
