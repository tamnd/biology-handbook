---
title: Đọc một phương trình của sự thay đổi
source: content/F5-mathematical-models-in-biology/03-rates-of-change/02-reading-an-equation-of-change.md
source_hash: "2f198392"
translator: agent:f5-ch03
reviewed_by: ""
---

Hãy trở lại thửa ruộng. Bọ và giun ngoi lên khỏi đất ướt, và lũ cò đã trông thấy. Bạn ngồi trên bờ và đếm. Mỗi giờ có khoảng 60 con bay tới. Con nào ăn xong thì bay đi, và trung bình mỗi con ở lại hai giờ. (Các con số này là bịa ra, để bạn có cái mà tính.)

Trên ruộng có bao nhiêu con cò? Con số ấy tăng thêm bằng số con bay tới và giảm đi bằng số con bay đi. Không có gì khác làm nó thay đổi được. Câu này là mẹ của gần như mọi phương trình trong tập sách:

> thay đổi trong mỗi đơn vị thời gian = cái đi vào $-$ cái đi ra.

## Từ câu nói tới các số hạng

*Cái đi vào.* Trong câu chuyện của ta, trên ruộng đang có bao nhiêu con thì cũng thế: mỗi giờ có 60 con tới. Đây là một hằng số. Hãy viết nó là $k$.

*Cái đi ra.* Ở đây thì số con đang có lại quan trọng. Khi có 100 con đứng trên ruộng, trong phút tiếp theo số con bay đi nhiều gấp mười lần so với khi có 10 con. Con nào cũng có cơ hội bay đi như nhau, dù đứng cạnh con nào. Một con cò ở lại trung bình hai giờ thì bay đi với tốc độ một nửa mỗi giờ. Hãy viết tốc độ này là $g$, và gọi số cò là $x$. Khi ấy mỗi giờ có $g x$ con bay đi. Gộp lại:

$$ \frac{dx}{dt} = k - g\,x. $$ {#eq:f5-03-make-lose}

::: definition def:f5-03-rate-equation (Phương trình tốc độ) {lean="none: a name for a kind of model, not a statement of mathematics"}
Một **phương trình tốc độ** cho biết tốc độ thay đổi của một [[state-variable|biến trạng thái]] tại mỗi thời điểm. Tốc độ ấy là tổng mọi dòng đi vào trừ tổng mọi dòng đi ra, mỗi dòng được viết theo trạng thái tại thời điểm đó. Một nghiệm là một đường cong theo thời gian tuân theo phương trình tại mọi thời điểm và bắt đầu từ một giá trị cho trước.
:::

Cũng mô hình ấy có thể vẽ ra, như ở @fig:f5-03-boxes-and-arrows (a). Ô là biến trạng thái. Mũi tên liền là một dòng, tức những con cò đi vào hay đi ra. Mũi tên đứt nét có dấu cộng là một ảnh hưởng: trong ô càng nhiều cò thì dòng đi ra càng lớn. Không có mũi tên đứt nét nào tới dòng đi vào, vì số cò trên ruộng không làm đổi số con bay tới. Khi lời nói, hình ô và phương trình không khớp nhau, có một thứ bị sai.

::: figure fig:f5-03-boxes-and-arrows {fig=f5-03-boxes-and-arrows width=1 alt="Bốn sơ đồ với những ô bo góc, dưới mỗi sơ đồ là phương trình của nó. a: ô tên cò với một mũi tên liền đi vào ghi k và một mũi tên liền đi ra ghi g x; một mũi tên đứt nét có dấu cộng đi từ ô tới mũi tên đi ra. b: ô tên cây với một mũi tên liền đi vào ghi r N; một mũi tên đứt nét có dấu cộng đi từ ô tới mũi tên đi vào. c: ô tên caffeine chỉ có một mũi tên liền đi ra ghi g c; một mũi tên đứt nét có dấu cộng đi từ ô tới mũi tên đi ra. d: ô tên nước chỉ có một mũi tên liền đi ra ghi m và không có mũi tên đứt nét nào."}
Bốn câu nói vẽ thành ô và mũi tên. Mũi tên liền là một dòng, mũi tên đứt nét là một ảnh hưởng, kèm dấu của nó. (a) Cò: một dòng đi vào không đổi, và một phần mất đi tính cho mỗi con. (b) Lục bình: mỗi cây tạo ra cây mới. (c) Caffeine: phân tử nào cũng có thể mất đi. (d) Một bể nước có máy bơm.
:::

## Bốn loại số hạng

Để đọc một số hạng, hãy hỏi hai câu. Nó thêm vào hay lấy đi? Và độ lớn của nó phụ thuộc vào cái gì?

| Câu chuyện nói | Số hạng | Nó phụ thuộc vào |
|---|---|---|
| Mỗi giờ có 60 con cò bay tới | $+\,k$ | không gì trong ô |
| Mỗi ngày, mỗi cây tạo ra $r$ cây mới | $+\,r N$ | số đang có |
| Mỗi con cò bay đi với tốc độ $g$ | $-\,g x$ | số đang có |
| Mỗi giờ, máy bơm hút đi $m$ lít | $-\,m$ | không gì trong ô |

Mấy chữ "cho mỗi con", "cho mỗi cây" là dấu hiệu của một số hạng nhân với trạng thái. Mấy chữ "tổng cộng" là dấu hiệu của một hằng số. Hãy cẩn thận với hàng cuối. Một khoản mất không đổi cứ tiếp tục cả khi ô đã rỗng, và khi ấy phương trình nói rằng con số xuống dưới không. Máy bơm thật thì hút phải không khí và dừng.

## Cho phương trình chạy bằng tay

Lấy $k = 60$ mỗi giờ và $g = 0.5$ mỗi giờ. Hãy lập bảng xem phương trình nói gì khi số cò khác nhau. Bạn hãy che cột cuối lại và tự điền.

| Số cò trên ruộng | Tới mỗi giờ | Đi mỗi giờ | Thay đổi mỗi giờ |
|---|---|---|---|
| 0 | 60 | 0 | +60 |
| 40 | 60 | 20 | +40 |
| 100 | 60 | 50 | +10 |
| 120 | 60 | 60 | 0 |
| 160 | 60 | 80 | $-20$ |

Bảng này không có thời gian, vậy mà nó đã kể xong câu chuyện. Khi có ít cò, con số tăng nhanh, còn gần 120 thì tăng chậm. Ở 120 nó đứng yên, dù mỗi giờ vẫn có 60 con tới và 60 con đi. Và nếu một đàn 160 con sà xuống, con số sẽ giảm trở lại.

Bây giờ cho thời gian chạy, với bước một giờ. Trong giờ đầu có 60 con tới và không con nào đi: 60 con. Trong giờ thứ hai có 60 con tới và 30 con đi: 90 con.

| Số giờ sau buổi trưa | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|---|
| Bước một giờ | 0 | 60 | 90 | 105 | 112,5 | 116,3 | 118,1 |
| Chính phương trình | 0 | 47,2 | 75,9 | 93,2 | 103,8 | 110,1 | 114,0 |

Hàng thứ hai lấy từ một công thức ở @sec:making-and-losing-at-once. Bước lớn làm các con số lúc đầu cao quá, nhưng nó vẫn đi tới cùng một mức.

::: pitfall pit:f5-03-half-per-hour (Tốc độ một nửa mỗi giờ không phải là mất một nửa trong một giờ)
Giả sử không còn con nào bay tới, và trên ruộng đang có 100 con. Tốc độ mất là 0,5 mỗi giờ cho mỗi con. Sau một giờ, số còn lại không phải 50 con mà khoảng 61 con. Trong phút đầu, tốc độ bay đi là 50 con mỗi giờ. Nửa giờ sau, số cò đã ít hơn, và tốc độ ấy chỉ còn 39 con mỗi giờ. Một tốc độ thậm chí có thể lớn hơn 1 mỗi giờ: khi mỗi con ở lại trung bình 20 phút, nó là 3 mỗi giờ.
:::

::: example ex:f5-03-story-to-equation (Từ câu chuyện tới phương trình)
*Câu chuyện.* Vào mùa mưa, mỗi ngày mưa đem 200 lít nước vào bể của làng. Các gia đình lấy đi 120 lít mỗi ngày. Mỗi ngày, một phần hai mươi lượng nước đang có trong bể rỉ ra qua một vết nứt.

*Phương trình.* Ô là $w$, lượng nước trong bể tính bằng lít. Mưa tới theo tổng số: $+200$. Các gia đình lấy theo tổng số: $-120$. Vết nứt thì phụ thuộc vào lượng nước đang có: $-0.05\,w$. Vậy mỗi ngày $w$ thay đổi $80 - 0.05\,w$.

*Đọc ngược lại.* Khi bể rỗng, nước dâng 80 lít mỗi ngày. Nó đứng yên khi $0.05\,w = 80$, tức là ở 1 600 lít.
:::

::: check chk:f5-03-read-aloud
Hãy nói bằng lời xem phương trình này kể gì về số ốc $x$ trong một cái ao: tốc độ thay đổi của $x$ là $5 + 0.2\,x - 0.3\,x$, với thời gian tính bằng tuần. Gọi tên ba dòng.
:::
