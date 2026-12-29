---
title: Số vòng mỗi phút nói quá ít
source: content/F7-laboratory-methods/05-spinning/03-turns-per-minute-tell-too-little.md
source_hash: "0ed45877"
translator: agent:f7-ch05
reviewed_by: ""
---

Hai rotor nằm trên một mặt bàn. Một cái vừa trong lòng bàn tay bạn. Cái kia phải bê bằng hai tay. Cả hai đều dán nhãn: "10 000 vòng mỗi phút". Hai sinh viên làm theo cùng một dòng của một bài báo, mỗi người một rotor, và thu được hai phần cặn khác nhau. Không ai làm sai.

## Hai rotor cùng một tốc độ

Đáy ống cách trục \qty{5}{cm} ở rotor nhỏ và \qty{15}{cm} ở rotor lớn, như trong @fig:f7-05-two-rotors. Hãy đưa cả hai vào quy tắc của mục trước:

- rotor nhỏ: $1.118 \times 10^{-5} \times 5 \times 10000^2 = 5590$ lần trọng lực;
- rotor lớn: $1.118 \times 10^{-5} \times 15 \times 10000^2 = 16770$ lần trọng lực.

Bán kính gấp ba cho lực gấp ba. Một hạt trên vòng tròn rộng hơn phải bị bẻ cong trên một quãng đường dài hơn trong cùng thời gian. Vì thế số vòng quay không nói lên điều gì cho đến khi bạn biết bán kính. Một bài báo chỉ in "10 000 rpm" (số vòng mỗi phút) đã giữ lại một nửa thông tin cho riêng mình.

::: figure fig:f7-05-two-rotors {fig=f7-05-two-rotors width=1 alt="Hai rotor nhìn từ trên xuống, vẽ cùng một tỉ lệ, đều quay 10 000 vòng mỗi phút. Rotor nhỏ có sáu ống, đầu ngoài cách trục 5 xentimét, và 5 590 lần trọng lực. Rotor lớn có tám ống, đầu ngoài cách trục 15 xentimét, và 16 770 lần trọng lực."}
Hai rotor có cùng số vòng quay, vẽ cùng một tỉ lệ. Lực ở cuối ống bên phải lớn gấp ba lần.
:::

Muốn có lực lớn ấy trong rotor nhỏ, bình phương của số vòng phải lớn gấp ba. Vậy bạn cần $10000 \times \sqrt{3} = 17320$ vòng mỗi phút.

Bán kính cũng thay đổi ngay bên trong một ống. Giả sử mặt chất lỏng cách trục \qty{5}{cm} và đáy cách trục \qty{9}{cm}. Ở 10 000 vòng mỗi phút, lực là 5 590 lần trọng lực ở trên và 10 060 lần ở đáy. Có bài báo cho giá trị lớn nhất, có bài cho giá trị trung bình, và một bài cẩn thận thì nói rõ là giá trị nào. Một sự chênh nhau gần hai lần có thể ẩn ở đây.

Vậy đây là những gì người đọc muốn thấy: lực tương đối, chỗ trong ống mà lực ấy đúng, và thời gian. Tên của rotor cũng giúp được, vì nơi làm ra nó đã in sẵn bán kính.

## Một con số thuộc về hạt

Chia tốc độ của một hạt cho gia tốc, và bạn được một con số không còn phụ thuộc vào rotor.

::: definition def:f7-05-sedimentation-coefficient (Hệ số lắng) {lean="none: a quotient of two measured quantities"}
**Hệ số lắng** của một hạt trong một chất lỏng là tốc độ của nó chia cho gia tốc của rotor đang quay:
$$ s = \frac{v}{\omega^2 r}. $$
Đơn vị của nó là thời gian. Với những hạt nhỏ người ta dùng *svedberg*, kí hiệu S: một svedberg là $10^{-13}$ giây.
:::

Một $s$ lớn có nghĩa là "đến sớm". Với một quả cầu, @eq:f7-05-settling-speed cho biết trong đó có gì: $s = d^2(\rho_\mathrm{p} - \rho)/(18\eta)$. Kích thước lại vào dưới dạng bình phương, và chất lỏng cũng được tính. Cùng một hạt có một $s$ khác trong nước đường đặc so với trong nước muối loãng.

Có lẽ bạn đã gặp đơn vị này mà không biết. [[ribosome>|Ribosome]] của tế bào nấm men được gọi là ribosome 80S [@benshem2011]. Cái tên ấy là một tốc độ: nó lắng với 80 svedberg. Ti thể nguyên vẹn từ gan chuột cống (*Rattus norvegicus*) có khoảng 10 000 svedberg, đo trong nước đường [@deduve1975].

::: example ex:f7-05-how-long (Bao lâu thì tất cả tới nơi?)
Một ống chứa \qty{5}{cm} chất lỏng. Rotor cho 10 000 lần trọng lực, và ta lấy lực này cho cả ống. Ti thể cần bao lâu cho trọn quãng đường, và ribosome cần bao lâu?

*Ti thể.* Tốc độ là $s$ nhân với gia tốc:
$$ v = \qty{1.0e-9}{s} \times 10000 \times \const{g} = \qty{9.8e-5}{m/s}. $$
Cho \qty{0.05}{m} chúng cần 510 giây, tức 8,5 phút.

*Ribosome.* Hệ số của chúng nhỏ hơn $10000/80 = 125$ lần, nên thời gian dài gấp 125 lần, gần 18 giờ. Ở 100 000 lần trọng lực, thời gian giảm còn một phần mười, chưa đến hai giờ.

:::

Các khoảng thời gian này là kế hoạch của mục sau. Một lần quay yếu đưa những thứ lớn xuống và để lại phần lớn những thứ nhỏ. Rồi người ta quay phần dịch trong mạnh hơn.

::: simulation sim:f7-05-spin (Ba cỡ hạt trên đường xuống đáy ống) {sim=spin}
Chương trình `spin` theo dõi các quả cầu nhỏ thuộc ba cỡ trong một ống đang quay, từ giây đầu tiên đến khi thành cặn ở đáy. Ở mỗi thời điểm, lực đẩy của rotor và lực ma sát của chất lỏng cân bằng nhau, và điều đó cho ta tốc độ của quả cầu. Các con số là tự đặt ra: đường kính 5, 1 và 0,1 µm, và chất lỏng có điểm giữa cách trục quay 8 cm. Nó ghi diễn biến vào `sims/F7/spin/out/`. Ở 3 000 vòng mỗi phút, lực li tâm tương đối ở giữa bằng 805 lần trọng lực. Sau 10 phút, cặn chứa toàn bộ các quả cầu lớn, 48,9 phần trăm các quả cầu vừa và 0,5 phần trăm các quả cầu nhỏ. Quả cầu vừa cuối cùng cần 21,8 phút. Tốc độ gấp đôi cho 3 221 lần trọng lực, và chính quả cầu ấy xuống tới đáy sau 5,46 phút, một phần tư thời gian. Lớp cặn có đủ các quả cầu lớn cũng chứa cả những quả nhỏ hơn đã xuất phát ở gần đáy. Nó giàu một loại hơn, chứ không tinh khiết.

*Điều nó bỏ qua.* Rotor thật cần thời gian để đạt tốc độ và để dừng lại. Trong nhiều rotor, ống nằm nghiêng, và hạt chạm vào thành ống trước. Hạt thật không phải là những quả cầu cùng một cỡ. Trong hỗn hợp đặc, chúng cản đường nhau. Những hạt nhỏ nhất còn lan ra do khuếch tán, và điều này chống lại việc tạo cặn.

*Điều nên thay đổi.* Trong thư mục `sims`, hãy chạy `go run ./F7/spin -radius 16`. Số vòng mỗi phút vẫn như cũ, còn lực li tâm tương đối bây giờ là 1 610. Khi ấy cặn có 92,4 phần trăm các quả cầu vừa sau 10 phút. Sau đó hãy chạy với `-minutes 0.25`, và trước khi xem hãy nói một lần quay 15 giây có thể đưa cỡ nào trong ba cỡ xuống đáy.
:::

## Vì sao nắp phải đóng

Một rotor chạy hết tốc độ chứa nhiều năng lượng, và nó phải cân bằng. Hãy nghĩ đến hai ống ở hai phía đối nhau, một ống nặng hơn \qty{1}{g}. Ở 100 000 lần trọng lực, gam ấy kéo trục như một vật nặng \qty{100}{kg}, lúc về phía này, lúc về phía kia, hàng trăm lần trong một giây. Vì vậy các ống đứng đối nhau với khối lượng bằng nhau, nắp máy khoá cho đến khi rotor đứng yên, và mỗi rotor có một tốc độ cao nhất cùng một cuốn sổ ghi các lần chạy. Kim loại biết mỏi. Ngày 16 tháng 12 năm 1998, một rotor nhôm lớn trong một phòng thí nghiệm ở Hoa Kỳ vỡ ra khi mới chạy được khoảng một giờ. Các mảnh văng qua cửa máy, vào tường và qua bốn ô cửa sổ. Không ai bị thương [@pennrotor]. Một phòng thí nghiệm nghĩ thế nào về những rủi ro như vậy, Chương 4, An toàn và đúng quy định, sẽ kể.

::: check chk:f7-05-which-line
Dòng nào dưới đây cho phép một phòng thí nghiệm khác lặp lại lần quay, và các dòng kia thiếu gì? (a) "10 phút ở 12 000 rpm". (b) "10 phút ở 12 000 g, tính ở đáy ống". (c) "hết tốc độ trong cái máy nhỏ".
:::

::: check chk:f7-05-double-turns
Một lần quay ở 5 000 vòng mỗi phút cần 40 phút để đưa một loại hạt xuống. Cũng rotor ấy, ở 10 000 vòng mỗi phút thì cần bao lâu? Bạn giả định điều gì?
:::
