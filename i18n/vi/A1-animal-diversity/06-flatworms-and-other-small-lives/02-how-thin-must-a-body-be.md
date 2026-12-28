---
title: Một cơ thể phải mỏng đến đâu?
source: content/A1-animal-diversity/06-flatworms-and-other-small-lives/02-how-thin-must-a-body-be.md
source_hash: "2f424cba"
translator: agent:a1-ch06
reviewed_by: ""
---

Hãy nhìn lại con giun trong suối. Nó nằm dẹt trên đá, và nước chảy qua nó. Trên da nó, nước đầy oxygen. Vào sâu nửa milimét, một tế bào cơ dùng oxygen trong từng giây. Oxygen đi từ chỗ này đến chỗ kia bằng cách nào?

Không có gì chở nó. Không có máu, cũng không có ống dẫn không khí. Các phân tử oxygen đi lang thang: mỗi phân tử bị hàng xóm xô đẩy và lúc đi bên này, lúc đi bên kia. Đó là [[diffusion>|sự khuếch tán]]. Quyển C1 đo nó. Từ chỗ có nhiều, số phân tử lên đường nhiều hơn từ chỗ có ít. Vì thế oxygen trôi dần từ da, nơi có nhiều, vào giữa, nơi có ít.

## Hai thứ kéo ngược nhau

Trên đường vào trong, oxygen gặp những tế bào đói. Các tế bào sát da lấy phần của mình trước, và phần còn lại đi tiếp. Bây giờ hãy làm con giun dày hơn. Hai điều cùng lúc trở nên tệ hơn. Sau cùng một mảnh da có nhiều tế bào cần oxygen hơn. Và đường đến tế bào cuối cùng dài hơn.

@fig:a1-06-oxygen-sheet cho thấy ba tấm của cùng một mô trong cùng một thứ nước.

::: mechanism mech:a1-06-three-sheets (Điều xảy ra khi một tấm mô sống dày lên)
1. Tấm mỏng. Oxygen vào qua cả hai mặt, các tế bào dùng một phần trên đường, và ở giữa vẫn còn nhiều.
2. Tấm dày hơn. Nhiều tế bào hơn dùng nhiều oxygen hơn, và phần giữa nhận chút cuối cùng. Tấm đã dày hết mức có thể.
3. Tấm quá dày. Mọi oxygen đã bị dùng hết trước khi đến giữa. Các tế bào của lõi không nhận được gì.

::: figure fig:a1-06-oxygen-sheet {fig=a1-06-oxygen-sheet width=1 alt="Ba hình cạnh nhau. Mỗi hình cho thấy một tấm mô nằm giữa hai lớp nước, và bên cạnh là đường cong của oxygen từ mặt da trên đến mặt da dưới. Hình a, tấm dày 0,50 milimét: đường cong hạ xuống 66 phần trăm ở giữa. Hình b, tấm dày 0,86 milimét: đường cong chạm số không ở giữa. Hình c, tấm dày 1,40 milimét: đường cong chạm số không ở 0,43 milimét dưới mỗi mặt da, và giữa đó là một cái lõi nhạt màu dày 0,54 milimét."}
Oxygen trong ba tấm mô sống, tính bằng các con số của @ex:a1-06-one-worm. Đường cong bên phải mỗi tấm cho biết oxygen ở mỗi độ sâu, tính theo phần của oxygen trong nước. Phần lõi gạch chéo không nhận được gì. Các độ dày được vẽ theo một tỉ lệ.
:::
:::

Đường cong trong hình (a) dốc ở da và phẳng ở giữa. Vì sao? Mọi oxygen mà tất cả các tế bào phía sau dùng đều phải đi qua da. Ở nửa đường vào giữa, một nửa số tế bào ấy vẫn còn chờ, nên một nửa dòng là đủ. Ngay ở giữa thì không có gì đi qua, vì các tế bào phía bên kia được nuôi từ mặt kia.

## Mô hình

Một mô hình bỏ bớt nhiều thứ để một câu hỏi có câu trả lời rõ ràng. Đây là các quy tắc của nó.

::: model mod:a1-06-still-sheet (Một tấm mô sống có oxygen ở cả hai mặt) {lean="none: a list of assumptions about tissue"}
1. Cơ thể là một tấm phẳng có độ dày $h$. Nó rộng đến mức các mép không quan trọng.
2. Nước ở cả hai mặt luôn giữ cùng một nồng độ oxygen, $c$.
3. Bên trong, oxygen di chuyển bằng khuếch tán mà thôi, với [[diffusion-coefficient>|hệ số khuếch tán]] $D$. Không có gì khuấy.
4. Mỗi mét khối mô dùng cùng một lượng oxygen trong mỗi giây, $m$, chừng nào còn oxygen ở đó.
:::

Nhiều oxygen hơn trong nước sẽ cho phép một tấm dày hơn. Khuếch tán nhanh hơn cũng vậy. Tế bào đói hơn sẽ làm giới hạn mỏng đi.

::: derivation der:a1-06-greatest-thickness (Độ dày lớn nhất) {lean="none: the steps use the mean of an even fall and no calculus"}
Hãy theo dõi oxygen đi vào qua một mét vuông của mặt da trên. Nó phải nuôi phần mô nằm dưới mét vuông ấy cho đến giữa.

*Bước 1: bao nhiêu phải đi vào?* Phần mô giữa da và chỗ chính giữa có thể tích $h/2$ mét khối, vì diện tích của nó là một mét vuông. Trong mỗi giây nó dùng $m \times h/2$. Tất cả lượng này đi qua da.

*Bước 2: phải dốc đến đâu?* Độ dốc cho biết nồng độ hạ bao nhiêu trên mỗi mét đường. Trong khuếch tán, dòng đi qua một mét vuông bằng $D$ nhân với độ dốc ấy. Vậy ở da, độ dốc là
$$ \frac{m \, h}{2D}. $$

*Bước 3: vào sâu hơn thì dốc đến đâu?* Dòng nhỏ dần một cách đều đặn trên đường, vì mỗi lớp tế bào lấy một lượng như nhau. Ở giữa, dòng bằng không. Vậy độ dốc cũng giảm đều từ giá trị ở da đến không, và giá trị trung bình của nó bằng một nửa giá trị ở da:
$$ \frac{m \, h}{4D}. $$

*Bước 4: mất bao nhiêu trên đường?* Toàn bộ mức hạ bằng độ dốc trung bình nhân với quãng đường, và quãng đường là $h/2$:
$$ \frac{m \, h}{4D} \times \frac{h}{2} = \frac{m \, h^2}{8D}. $$

*Bước 5: giới hạn.* Mức hạ không thể lớn hơn $c$, vì nồng độ không xuống dưới số không. Ở độ dày lớn nhất, mức hạ bằng $c$, và chỗ chính giữa nhận phân tử cuối cùng. Vậy $m h^2/(8D) = c$, và do đó
$$ h = \sqrt{\frac{8 D c}{m}}. $$ {#eq:a1-06-greatest-thickness}
:::

Từ một mặt đến giữa là một nửa của số ấy, $\sqrt{2Dc/m}$. Nếu con giun nằm trên một hòn đá không cho oxygen đi qua, và nó thở được qua lưng mà thôi, thì cả tấm không thể dày hơn một nửa này.

Hãy nhìn dấu căn. Oxygen gấp bốn cho độ dày gấp đôi, chứ không phải gấp bốn. Đó là câu trả lời cho câu hỏi thứ nhất của phần tiên đoán. Lí do nằm ở bước 4: một tấm dày gấp đôi có số tế bào phải nuôi gấp đôi, và đường đến chúng cũng dài gấp đôi. Như thế là mức hạ gấp bốn.

## Một con giun, với các con số

Bây giờ hãy đưa vào những gì người ta đã đo.

| Cái gì | Giá trị | Nó đến từ đâu |
| --- | --- | --- |
| $D$, tốc độ khuếch tán của oxygen trong mô | \qty{0.7e-9}{m^2/s} | khoảng một phần ba giá trị trong nước, từ các phép đo trên mô ếch [@sluys2019; @kihara2014] |
| $c$, oxygen trong nước no không khí, \qty{20}{°C} | \qty{0.28}{mol/m^3} | 9 mg trong mỗi lít [@sluys2019] |
| $m$, mức dùng của *Dugesia gonocephala*, \qty{15}{°C} | \qty{2.1e-3}{mol/(m^3 s)} | \qty{170}{\micro L} cho mỗi gam giun trong một giờ [@sluys2019] |

::: example ex:a1-06-one-worm (Độ dày lớn nhất của một con giun dẹp trong suối)
Các số đưa vào là $D = \qty{0.7e-9}{m^2/s}$, $c = \qty{0.28}{mol/m^3}$ và $m = \qty{2.1e-3}{mol/(m^3 s)}$. Vậy
$$ h = \sqrt{\frac{8 \times \qty{0.7e-9}{m^2/s} \times \qty{0.28}{mol/m^3}}{\qty{2.1e-3}{mol/(m^3 s)}}} = \qty{8.6e-4}{m}. $$
Đó là 0,86 mm, kém một milimét một chút. Từ da đến giữa là một nửa của số ấy, 0,43 mm.

*Nếu con giun dày nửa milimét thì sao?* Mức hạ đi theo bình phương của độ dày. Vậy chỗ chính giữa mất một phần bằng $(0.50/0.86)^2 = 0.34$ của oxygen và giữ lại 0,66, tức là 66 phần trăm.
:::

Con số này thuộc về con giun này và thứ nước này. Tế bào đói hơn có giới hạn nhỏ hơn. Quyển C1 kể về những quả cầu nhỏ gồm tế bào ung thư, dùng oxygen gấp khoảng 18 lần con giun này. Oxygen vào được chúng \qty{0.23}{mm} là hết [@grimes2014].

Một con giun tròn mình có da ở mọi phía, nên nó có thể dày hơn một tấm. Cũng cách nghĩ ấy cho đường kính lớn nhất là $\sqrt{16Dc/m}$, bằng 1,2 mm với các con số của ví dụ. Cả hai giới hạn có cùng một thông điệp. Khi không có một chất dịch chở oxygen, một con vật có thể dài và rộng bao nhiêu cũng được, nhưng nó không thể dày.

## Bài thực hành với thạch

Bạn có thể xem nửa chậm chạp của câu chuyện này trong bếp. Màu đi lang thang trong thạch như oxygen đi lang thang trong mô. Trong thạch không có gì ăn mất màu, nên ở đây câu hỏi không phải là màu đi được bao xa, mà là mất bao lâu. Quyển C1 có một bài thực hành với các khối lập phương (@lab:dye-in-gel). Ở đây ta lấy các tấm, và so sánh tấm mỏng với tấm dày.

::: lab lab:a1-06-jelly-sheets (Khi nào phần giữa nhạt màu biến mất?) {kind=home kit=kitchen hazard=1 adult=true minutes=60 days=2 replicates=3 people=none control="ba dải của mỗi độ dày trong nước thường, cắt cùng lúc với các dải kia"}
*Câu hỏi.* Hai tấm thạch nằm trong nước màu, một tấm dày \qty{4}{mm} và một tấm dày \qty{8}{mm}. Màu đi vào từ trên và từ dưới. Khi nào thì vạch nhạt cuối cùng ở giữa mỗi tấm biến mất?

*Dự đoán của bạn.* Tấm mỏng cần một thời gian nào đó. Tấm dày gấp đôi cần cùng thời gian ấy, gấp đôi, hay gấp bốn? Hãy viết ra kèm một lí do.

::: safety
Một người lớn rót nước nóng và cắt thạch. Màu thực phẩm làm bẩn quần áo và da: hãy mặc quần áo cũ. Đừng ăn thạch sau bài thực hành. Hãy để các bát xa tầm tay trẻ nhỏ, và rửa tay.
:::

*Bạn cần.* Gelatin trong không đường, hoặc thạch agar; màu thực phẩm sẫm; hai cái đĩa đáy phẳng; hai cái bát rộng; vài hạt gạo sống; một con dao; một cây thước có milimét; một cái đồng hồ; giấy trắng.

*Các bước.*

1. Hôm trước, làm thạch với lượng gelatin gấp đôi mức ghi trên gói. Đổ một lớp \qty{4}{mm} vào một đĩa và một lớp \qty{8}{mm} vào đĩa kia. Để cả hai trong tủ lạnh một đêm.
2. Đo độ dày của mỗi lớp ở ba chỗ, và ghi lại.
3. Cắt mười hai dải từ mỗi lớp, dài khoảng \qty{5}{cm} và rộng \qty{2}{cm}. Đặt các bát ở chỗ mát.
4. Đặt chín dải của mỗi độ dày vào nước màu, trên vài hạt gạo, để màu cũng đến được mặt dưới. Đặt ba dải còn lại của mỗi loại vào nước thường. Đây là đối chứng.
5. Sau 1 giờ, lấy ra một dải mỏng. Rửa nó, thấm khô, và cắt ngang ở giữa, xa hai đầu. Có một vạch nhạt giữa hai dải sẫm không? Tiếp tục với một dải mỏng mới sau mỗi nửa giờ, và với một dải dày mới sau mỗi giờ kể từ giờ thứ tư.
6. Khi vạch nhạt đã mất, mở ngay thêm hai dải của độ dày ấy, để bạn có ba dải. Cắt các dải đối chứng cùng lúc.

*Phân tích.* Lấy thời gian của tấm dày chia cho thời gian của tấm mỏng. Độ sâu mà một chất màu lang thang đạt tới tăng theo căn bậc hai của thời gian. Vậy đường dài gấp đôi cần thời gian gấp bốn. Chất màu mô phỏng ở Quyển C1 đi được \qty{2.8}{mm} trong 4 giờ. Với nhịp ấy, hai dải màu gặp nhau trong tấm mỏng sau khoảng 2 giờ và trong tấm dày sau khoảng 8 giờ.

*Điều gì có thể sai.* Màu không có mép rõ, nên hãy chọn một sắc độ làm mức "nhạt" và giữ nguyên mức ấy. Một tấm nằm sát đáy bát nhận màu từ một phía mà thôi. Thạch ấm thì mềm ra, và rìa của dải nhận màu từ bên cạnh. Thời gian được biết với sai số bằng khoảng cách giữa hai lần cắt.

*Dọn dẹp.* Thạch bỏ vào rác nhà bếp, không đổ xuống bồn rửa. Rửa các bát.
:::

::: check chk:a1-06-hungry-worm
Một con giun dẹp thứ hai dùng oxygen gấp bốn lần con giun của @ex:a1-06-one-worm. Độ dày lớn nhất của nó trong cùng thứ nước ấy là bao nhiêu?
:::

::: check chk:a1-06-flat-middle
Vì sao đường cong của oxygen phẳng ở chỗ chính giữa của một tấm nhận oxygen từ cả hai mặt?
:::

::: check chk:a1-06-wider
Một con giun dẹp lớn lên đến bề rộng gấp đôi và chiều dài gấp đôi, còn độ dày giữ nguyên. Mô hình nói gì về oxygen ở giữa nó?
:::
