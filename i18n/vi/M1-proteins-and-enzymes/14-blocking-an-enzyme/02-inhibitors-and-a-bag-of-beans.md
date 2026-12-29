---
title: Chất ức chế và một túi đậu
source: content/M1-proteins-and-enzymes/14-blocking-an-enzyme/02-inhibitors-and-a-bag-of-beans.md
source_hash: "a974e3c0"
translator: agent:m1-ch14
reviewed_by: ""
---

Bỏ mười hạt đậu trắng và mười hạt đậu đỏ cùng cỡ vào một cái túi vải. Nhắm mắt lại, lấy ra một hạt, nhìn nó, bỏ lại và lắc. Trong một nửa số lần bốc, hạt là màu đỏ. Giờ thêm hai mươi hạt đậu đen và bốc lại. Màu đỏ đến trong một lần bốc trên bốn. Bạn chưa hề lấy đi một hạt đậu đỏ nào.

Cái túi này là một mô hình của một enzyme có chất ức chế cạnh tranh. Nó cho đúng những con số như phương trình mà các nhà hoá sinh dùng, và mục này cho thấy vì sao.

## Ba trạng thái và tỉ lệ của chúng

Hãy theo dõi một phân tử enzyme trong một thời gian dài và ghi trạng thái của nó mỗi giây. Khi không có chất ức chế, trung tâm trống hoặc giữ cơ chất. Khi có chất ức chế cạnh tranh thì có trạng thái thứ ba: trung tâm giữ chất ức chế. Không có trạng thái thứ tư, vì hai thứ loại trừ lẫn nhau.

Tốc độ tỉ lệ với phần thời gian mà trung tâm giữ cơ chất. Vậy ta cần tỉ lệ của ba trạng thái.

Chương 11, Đo tốc độ, cho cặp thứ nhất. Khi cơ chất đậm đặc bằng [[michaelis-constant|hằng số Michaelis]] $K_\mathrm{M}$, trung tâm đầy cũng thường như khi nó trống. Ở gấp đôi nồng độ ấy, nó đầy thường gấp đôi. Nói bằng lời: *bị cơ chất chiếm so với trống thì như $[\text{S}]$ so với $K_\mathrm{M}$*.

Cặp thứ hai có cùng dạng. Chất ức chế gắn vào rồi rơi ra, và cái bám của nó có một [[dissociation-constant|hằng số phân li]]. Với một chất ức chế, hằng số này có một cái tên riêng.

::: definition def:m1-14-inhibition-constant (Hằng số ức chế) {lean="none: a name of a measured constant"}
**Hằng số ức chế** $K_\mathrm{i}$ là hằng số phân li của phức chất giữa một enzyme với chất ức chế của nó. Ở nồng độ chất ức chế tự do bằng $K_\mathrm{i}$, và không có cơ chất, một nửa số phân tử enzyme giữ một chất ức chế. $K_\mathrm{i}$ nhỏ nghĩa là bám chặt.
:::

Vậy *bị chất ức chế chiếm so với trống thì như $[\text{I}]$ so với $K_\mathrm{i}$*. Giờ cho trạng thái trống bấy nhiêu hạt đậu như $K_\mathrm{M}$ tính bằng micromol trên lít. Khi đó hai trạng thái kia theo sau:

| Trạng thái của trung tâm | Đậu | Số hạt đậu |
| --- | --- | --- |
| trống | trắng | $K_\mathrm{M}$ |
| giữ cơ chất | đỏ | $[\text{S}]$ |
| giữ chất ức chế | đen | $K_\mathrm{M}\,[\text{I}]/K_\mathrm{i}$ |

Một lần bốc từ túi là một lần nhìn enzyme. Phần đậu đỏ là phần của tốc độ cực đại.

## Phương trình

Phần đỏ là số đỏ chia cho tất cả.

::: derivation der:m1-14-competitive-rate (Tốc độ khi có chất ức chế cạnh tranh) {lean="none: algebra with the three states of a chemical picture"}
Tốc độ $v$ bằng tốc độ cực đại $V_\mathrm{max}$ nhân với phần enzyme đang giữ cơ chất, $[\text{S}]/(K_\mathrm{M} + [\text{S}] + K_\mathrm{M}\,[\text{I}]/K_\mathrm{i})$. Hai số hạng ở dòng dưới có chung thừa số $K_\mathrm{M}$. Gộp chúng lại:

$$v = V_\mathrm{max}\,\frac{[\text{S}]}{K_\mathrm{M}\left(1 + [\text{I}]/K_\mathrm{i}\right) + [\text{S}]}$$ {#eq:m1-14-competitive}

Đây là [[michaelis-menten-equation|phương trình Michaelis-Menten]] với một thay đổi. Ở chỗ của $K_\mathrm{M}$ là một số lớn hơn, $K_\mathrm{M}(1 + [\text{I}]/K_\mathrm{i})$. Tốc độ cực đại không đổi.
:::

Nói bằng lời. Một chất ức chế cạnh tranh làm enzyme trông như thể nó có một hằng số Michaelis lớn hơn. Cần nhiều cơ chất hơn để có cùng tốc độ, theo thừa số $1 + [\text{I}]/K_\mathrm{i}$. Phương trình giả định rằng chất ức chế gắn vào rồi rơi ra nhiều lần trong lúc đo, và rằng chỉ một phần rất nhỏ của nó bị gắn nên nồng độ tự do coi như bằng nồng độ đã thêm vào.

::: example ex:m1-14-malonate-rate (Malonate làm chậm enzyme bao nhiêu?)
Lấy hai hằng số của mục trước, \qty{355}{μmol/L} cho succinate và \qty{14.8}{μmol/L} cho malonate. Dùng số đầu thay cho $K_\mathrm{M}$. Cả hai acid đều có mặt ở \qty{1000}{μmol/L}.

*Không có malonate.* Phần của tốc độ cực đại là $1000/(355 + 1000) \approx 0.738$.

*Có malonate.* Thừa số là $1 + 1000/14.8 \approx 68.6$, nên hằng số biểu kiến là $355 \times 68.6 \approx 24{,}300$ micromol trên lít. Phần ấy là $1000/(24300 + 1000) \approx 0.0395$.

Còn lại khoảng 5 % tốc độ trước đó. Để lấy lại đủ 0,738 bạn sẽ cần nhiều succinate hơn 68,6 lần, khoảng \qty{69}{mmol/L}.
:::

Dòng cuối trả lời câu hỏi thứ nhất của phần mở đầu. Thêm cơ chất quả thật đưa tốc độ trở lại. Ở đây nhiều gấp một trăm lần là đủ.

@fig:m1-14-bean-bags cho thấy các hạt đậu và các đường cong.

::: figure fig:m1-14-bean-bags {fig=m1-14-bean-bags width=1 alt="Khung a: hai túi đậu. Túi trên chứa 10 hạt trắng và 10 hạt đỏ, túi dưới cũng thế và thêm 20 hạt đen. Khung b: tốc độ theo lượng cơ chất. Đường cong màu xanh, không có chất chặn, đi qua một nửa ở 1 lần hằng số Michaelis; đường cong màu cam gạch nối, có chất chặn, ở 3 lần. Cả hai đi lên tới cùng một đỉnh."}
Một mô hình trong hai dạng. (a) Hạt trắng là trung tâm trống, hạt đỏ là trung tâm có cơ chất, hạt đen là trung tâm có chất chặn. (b) Cùng trường hợp ấy vẽ thành đường cong của @eq:m1-14-competitive, với một chất chặn ở gấp đôi hằng số ức chế của nó.
:::

Trong túi, $[\text{I}]$ bằng $2\,K_\mathrm{i}$, nên thừa số là 3. Với 10 hạt đỏ, phần ấy là 10 trên 40, một phần tư. Để đưa nó về một nửa bạn cần 30 hạt đỏ, ba lần 10, đúng như đường cong nói.

## Hãy thử nó

::: lab lab:m1-14-bag-of-beans (Một cái túi hành xử như một enzyme) {kind=home kit=kitchen adult=false hazard=0 minutes=40 days=1 replicates=5 people=none control="cùng cái túi ấy nhưng không có hạt đen, và một cái túi mà không màu nào sờ ra được"}
*Câu hỏi.* Một chất chặn chiếm chỗ có bị thêm cơ chất lấn át được không, và một chất chặn không chiếm chỗ thì sao?

*Dự đoán của bạn.* Cái túi có 10 hạt trắng, 10 hạt đỏ và 20 hạt đen. Bạn thêm 20 hạt đỏ nữa. Phần của 40 lần bốc sẽ là màu đỏ là bao nhiêu? Hãy viết một con số.

::: safety
Đậu khô là những mẩu nhỏ: giữ chúng xa trẻ nhỏ và xa mũi, tai. Đậu tây sống làm người ta ốm, nên không ăn bất cứ thứ gì từ bài thực hành này.
:::

*Bạn cần.* Một cái túi vải không nhìn xuyên được, 10 hạt trắng, 30 hạt đỏ và 20 hạt đen hoặc cúc áo cùng cỡ và cùng cảm giác sờ, một đồng xu, giấy và một cây bút chì.

*Các bước.*

1. *Đối chứng.* Bỏ 10 hạt trắng và 10 hạt đỏ vào túi. Lắc, bốc một hạt khi nhắm mắt, đánh dấu màu của nó, rồi *bỏ lại*. Bốc 40 lần. Đó là một vòng. Làm năm vòng.
2. *Chất chặn đến.* Thêm 20 hạt đen. Làm năm vòng, mỗi vòng 40 lần.
3. *Thêm cơ chất.* Thêm 20 hạt đỏ, để có 30 hạt. Làm năm vòng, mỗi vòng 40 lần.
4. *Một kiểu chất chặn khác.* Trở lại 10 hạt trắng và 10 hạt đỏ. Khi một hạt đỏ ra, hãy tung đồng xu. Chỉ tính hạt đỏ nếu đồng xu ngửa mặt. Làm năm vòng.
5. *Thêm cơ chất lần nữa.* Thêm 20 hạt đỏ và lặp lại bước 4.

*Bảng của bạn.* Mỗi dòng cho một vòng: túi nào, trong 40 lần bốc có bao nhiêu lần tính là đỏ. Rồi tính trung bình và khoảng cho mỗi túi.

*Từ bảng tới một câu trả lời.* Mô hình chờ đợi 20, 10 và 20 trên 40 ở các bước 1 đến 3. Ở bước 4 nó chờ đợi 10, và ở bước 5 phần ấy là một nửa của 30 trên 40, nên là 15. Thêm cơ chất đưa túi trở lại như cũ ở bước 3. Ở bước 5 nó cũng nâng số đếm lên, nhưng không bao giờ quá 20 trên 40, dù bạn thêm bao nhiêu hạt đỏ.

*Điều gì có thể sai.* Cảm giác sờ là nguồn sai lớn: nếu hạt đen to hơn thì ngón tay bạn sẽ chọn chúng. Hãy kiểm với một túi 10 hạt đỏ và 10 hạt đen. Quên bỏ lại một hạt sẽ làm đổi túi. Và 40 lần bốc là ít. Sự tình cờ xê dịch số đếm của một vòng chừng ba đơn vị về mỗi phía, nên hãy xét theo trung bình của năm vòng.

*Dọn dẹp.* Bỏ đậu vào một cái lọ dán nhãn "không để ăn".

*Tiếp theo.* Tìm số hạt đậu cho một enzyme với $[\text{S}] = 2\,K_\mathrm{M}$ và $[\text{I}] = 3\,K_\mathrm{i}$, và kiểm lại câu trả lời của bạn.
:::

Chưa ai thử bài thực hành này với bộ dụng cụ của chúng ta. Để cho thấy sự tình cờ làm gì, một máy tính đã bốc các lần của bước 1 đến 3. Trung bình của năm vòng là 21,0, 10,8 và 20,4.

## Một con số phụ thuộc vào thí nghiệm

Các bài báo thường cho một con số khác, nồng độ của một chất ức chế làm giảm tốc độ còn một nửa. Nó dễ đo. Nhưng với một chất ức chế cạnh tranh, nó phụ thuộc vào cơ chất trong ống. Tốc độ còn một nửa khi dòng dưới của @eq:m1-14-competitive đã tăng gấp đôi, tức là khi $[\text{I}] = K_\mathrm{i}(1 + [\text{S}]/K_\mathrm{M})$.

Với ít cơ chất, số này gần bằng $K_\mathrm{i}$. Với cơ chất ở $9\,K_\mathrm{M}$, nó bằng mười lần $K_\mathrm{i}$. Hai phòng thí nghiệm có thể cùng nghiên cứu một phân tử và một enzyme, khác nhau mười lần ở con số này, mà cả hai đều đúng. Vậy hãy hỏi $K_\mathrm{i}$, hoặc nồng độ của cơ chất.
